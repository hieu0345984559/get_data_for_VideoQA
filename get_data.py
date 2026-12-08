
import shutil
import subprocess
import urllib.request
import zipfile
import tarfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / 'data'
DOWNLOAD_DIR = ROOT / 'downloads'

DATASETS = [
    'AGQA',
    'NExT-QA',
    'STAR',
    'Env-QA'
]

AGQA_URL = 'https://agqa-decomp.cs.washington.edu/data/agqa2/AGQA_balanced.zip'

NEXT_QA_REPO = 'https://github.com/doc-doc/NExT-QA.git'
NEXT_QA_VIDEO_ID = '1jTcRCrVHS66ckOUfWRb-rXdzJ52XAWQH'


def download_file(url, destination):

    destination.parent.mkdir(parents = True, exist_ok = True)

    print(f'\nDownloading: {destination.name}')

    request = urllib.request.Request(
        url,
        headers = {'User-Agent': 'Mozilla/5.0'}
    )

    with urllib.request.urlopen(request) as response:
        total_size = int(response.headers.get('Content-Length', 0))
        downloaded = 0

        with open(destination, 'wb') as file:

            while True:

                chunk = response.read(1024 * 1024)

                if not chunk:
                    break

                file.write(chunk)
                downloaded += len(chunk)

                if total_size:
                    percent = downloaded * 100 / total_size

                    print(
                        f'\rProgress: {percent:.1f}%',
                        end = '',
                        flush = True
                    )

    print('\nDownload completed.')


def extract_archive(archive, destination):

    destination.mkdir(parents = True, exist_ok = True)

    archive = Path(archive)

    try:

        if zipfile.is_zipfile(archive):

            with zipfile.ZipFile(archive) as file:
                file.extractall(destination)

            return True

        if tarfile.is_tarfile(archive):

            with tarfile.open(archive) as file:
                file.extractall(destination, filter = 'data')

            return True

        if shutil.which('7z'):

            subprocess.run(
                ['7z', 'x', str(archive), f'-o{destination}', '-y'],
                check = True
            )

            return True

        print(f'[!] Unsupported archive: {archive.name}')
        print('Install 7-Zip to extract this archive.')

        return False

    except Exception as error:

        print(f'[!] Extraction failed: {archive.name}')
        print(error)

        return False


def dataset_exists(name):

    folder = DATA_DIR / name

    return (
        folder.is_dir()
        and any(folder.iterdir())
    )


def prepare_agqa():

    destination = DATA_DIR / 'AGQA'

    if dataset_exists('AGQA'):
        print('[SKIP] AGQA already exists.')
        return True

    print('\n[AGQA] Preparing AGQA 2.0 Balanced...')

    archive = DOWNLOAD_DIR / 'AGQA' / 'AGQA_balanced.zip'

    try:

        if not archive.exists():
            download_file(AGQA_URL, archive)

        if not extract_archive(archive, destination):
            return False

        print('[SUCCESS] AGQA prepared.')
        return True

    except Exception as error:

        print(f'[FAILED] AGQA: {error}')
        return False


def prepare_nextqa():

    destination = DATA_DIR / 'NExT-QA'

    if dataset_exists('NExT-QA'):
        print('[SKIP] NExT-QA already exists.')
        return True

    print('\n[NExT-QA] Preparing dataset...')

    temp_dir = DOWNLOAD_DIR / 'NExT-QA'
    repo_dir = temp_dir / 'repository'
    video_archive = temp_dir / 'videos.zip'

    try:

        if not repo_dir.exists():

            temp_dir.mkdir(parents = True, exist_ok = True)

            subprocess.run(
                [
                    'git',
                    'clone',
                    '--depth',
                    '1',
                    NEXT_QA_REPO,
                    str(repo_dir)
                ],
                check = True
            )

        annotation_source = repo_dir / 'dataset' / 'nextqa'

        if not annotation_source.exists():
            raise FileNotFoundError(
                'NExT-QA annotations were not found in the repository.'
            )

        if not video_archive.exists():

            if shutil.which('gdown') is None:
                raise RuntimeError(
                    'Please install gdown first: pip install gdown'
                )

            subprocess.run(
                [
                    'gdown',
                    '--id',
                    NEXT_QA_VIDEO_ID,
                    '-O',
                    str(video_archive)
                ],
                check = True
            )

        destination.mkdir(parents = True, exist_ok = True)

        shutil.copytree(
            annotation_source,
            destination / 'annotations',
            dirs_exist_ok = True
        )

        if not extract_archive(
            video_archive,
            destination / 'videos'
        ):
            return False

        print('[SUCCESS] NExT-QA prepared.')
        return True

    except Exception as error:

        print(f'[FAILED] NExT-QA: {error}')
        return False


def prepare_manual_dataset(name):

    destination = DATA_DIR / name
    source = DOWNLOAD_DIR / name

    if dataset_exists(name):
        print(f'[SKIP] {name} already exists.')
        return True

    print(f'\n[{name}] Checking downloaded files...')

    if not source.exists():

        print(f'[WAITING] No local files found for {name}.')
        print(f'Place the downloaded files inside: {source}')

        return False

    files = [
        file
        for file in source.iterdir()
        if file.is_file()
    ]

    if not files:

        print(f'[WAITING] No files found for {name}.')
        return False

    destination.mkdir(parents = True, exist_ok = True)

    success = True

    for file in files:

        if file.suffix.lower() in [
            '.zip',
            '.tar',
            '.gz',
            '.tgz',
            '.7z'
        ]:

            if not extract_archive(file, destination):
                success = False

        elif file.suffix.lower() == '.z01':
            continue

        else:

            shutil.copy2(
                file,
                destination / file.name
            )

    if success and any(destination.iterdir()):

        print(f'[SUCCESS] {name} files prepared.')
        return True

    print(f'[INCOMPLETE] {name} requires additional files.')
    return False


def prepare_envqa():

    destination = DATA_DIR / 'Env-QA'
    source = DOWNLOAD_DIR / 'Env-QA'

    if dataset_exists('Env-QA'):
        print('[SKIP] Env-QA already exists.')
        return True

    if not source.exists():
        source.mkdir(parents = True, exist_ok = True)

    main_zip = source / 'env-qa_video.zip'

    parts = [
        source / f'env-qa_video.z0{i}'
        for i in range(1, 8)
    ]

    if main_zip.exists() and all(part.exists() for part in parts):

        merged_zip = source / 'env-qa_video-merged.zip'

        if shutil.which('zip') is None:

            print('[FAILED] Install the zip utility to merge Env-QA files.')
            return False

        try:

            subprocess.run(
                [
                    'zip',
                    '-F',
                    str(main_zip),
                    '--out',
                    str(merged_zip)
                ],
                check = True
            )

            if not extract_archive(merged_zip, destination):
                return False

        except Exception as error:

            print(f'[FAILED] Env-QA video extraction: {error}')
            return False

    return prepare_manual_dataset('Env-QA')


def show_status(results):

    print('\n' + '=' * 55)
    print('VIDEOQA DATASET STATUS')
    print('=' * 55)

    for name in DATASETS:

        status = results.get(name, False)

        print(
            f'[{ "READY" if status else "MISSING" }] {name}'
        )

    print('=' * 55)


def main():

    print('=' * 55)
    print('VIDEOQA DATA PREPARATION')
    print('=' * 55)

    results = {}

    DATA_DIR.mkdir(parents = True, exist_ok = True)
    DOWNLOAD_DIR.mkdir(parents = True, exist_ok = True)

    results['AGQA'] = prepare_agqa()
    results['NExT-QA'] = prepare_nextqa()
    results['STAR'] = prepare_manual_dataset('STAR')
    results['Env-QA'] = prepare_envqa()

    show_status(results)


if __name__ == '__main__':
    main()


