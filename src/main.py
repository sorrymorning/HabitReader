import fitz
from PIL import Image
import json
import os
from datetime import datetime

BOOK_PATH = "../books/book.pdf"
PAGE_DIR = "../pages/mybook"
DATA_FILE = "user_data.json"


def init_user_data(book_path: str, data_file: str = "user_data.json"):
    """
    Инициализирует файл user_data.json, если он не существует.
    """
    if not os.path.exists(data_file):
        user_data = {
            "current_book": os.path.basename(book_path),
            "page": 1,
            "started_at": datetime.today().strftime("%Y-%m-%d"),
            "last_read": None
        }
        with open(data_file, "w") as f:
            json.dump(user_data, f, indent=4)
        print(f"[✓] Файл {data_file} создан.")
    else:
        print(f"[i] Файл {data_file} уже существует.")



def get_current_page():
    if not os.path.exists(DATA_FILE):
        return 1
    with open(DATA_FILE) as f:
        return json.load(f).get("page", 1)

def update_page(page):
    with open(DATA_FILE, "w") as f:
        json.dump({"page": page}, f)

def render_page(pdf_path, page_number):
    os.makedirs(PAGE_DIR, exist_ok=True)
    doc = fitz.open(pdf_path)
    page = doc.load_page(page_number - 1)
    pix = page.get_pixmap()

    image_path = f"{PAGE_DIR}/page_{page_number:03d}.jpg"
    pix.save(image_path)

    return image_path

def show_page(image_path):
    img = Image.open(image_path)
    img.show()


if __name__ == "__main__":
    init_user_data(BOOK_PATH,DATA_FILE)
    current_page = get_current_page()
    image_path = render_page(BOOK_PATH, current_page)
    show_page(image_path)
    update_page(current_page + 1)