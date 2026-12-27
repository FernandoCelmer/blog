import os
import re
import ftplib
from datetime import date

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

FTP_HOST = os.environ.get("FTP_HOST")
FTP_USERNAME = os.environ.get("FTP_USERNAME")
FTP_PASSWORD = os.environ.get("FTP_PASSWORD")
FTP_PATH = os.environ.get("FTP_PATH")

SITE_URL = "https://fernandocelmer.com"
ROOT_FILES = [
    "index.html",
    "index.md",
    "robots.txt",
    "llms.txt",
    "sitemap.xml",
    ".htaccess",
]


def build_root_sitemap() -> None:
    with open("blog/sitemap.xml", encoding="utf-8") as source:
        blog_urls = re.findall(r"<loc>([^<]+)</loc>", source.read())

    urls = [f"{SITE_URL}/"] + [url for url in blog_urls if url != f"{SITE_URL}/"]
    today = date.today().isoformat()
    entries = "\n".join(
        f"  <url><loc>{url}</loc><lastmod>{today}</lastmod></url>" for url in urls
    )

    with open("sitemap.xml", "w", encoding="utf-8") as target:
        target.write(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{entries}\n"
            "</urlset>\n"
        )


def ftp_connect() -> ftplib.FTP:
    return ftplib.FTP(
        host=FTP_HOST,
        user=FTP_USERNAME,
        passwd=FTP_PASSWORD
    )


def ftp_run() -> None:
    session = ftp_connect()

    try:
        session.mkd(FTP_PATH)
    except Exception:
        pass

    build_root_sitemap()

    for name in ROOT_FILES:
        with open(name, 'rb') as root_file:
            session.storbinary(f'STOR {name}', root_file)

    for currentpath, folders, files in os.walk('blog'):
        host_path = currentpath.replace("blog", FTP_PATH)

        for folder in folders:
            path_folder = os.path.join(host_path, folder)
            print(f"---{path_folder}")

            try:
                session.mkd(path_folder)
            except Exception:
                pass

        for _file in files:
            path_file = os.path.join(currentpath, _file)
            host_file = os.path.join(host_path, _file)
            print(f"   |___{host_file}")

            try:
                _file = open(path_file, 'rb')
                session.storbinary(f'STOR {host_file}', _file)
            except Exception:
                pass


if __name__ == "__main__":
    ftp_run()
