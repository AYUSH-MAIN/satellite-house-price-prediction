import os
import io
import requests
import pandas as pd
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor, as_completed
from PIL import Image

# ================= CONFIG =================
TRAIN_PATH = "traincdc.xlsx"
TEST_PATH  = "test2.xlsx"

TRAIN_IMG_DIR = "images/train"
TEST_IMG_DIR  = "images/test"

MAPBOX_TOKEN = "pk.eyJ1IjoiYXl1dXNoaHNoIiwiYSI6ImNtanoyd3Y4bTYzYXMzZnM1eTc4YWVwbHEifQ.CW6_GKnBSfcjvhkZVY-AvQ"
IMG_ZOOM = 17
IMG_SIZE = (256, 256)

MAX_WORKERS = 24  # increase to 24 if your net is strong
TIMEOUT = 8
# ==========================================

os.makedirs(TRAIN_IMG_DIR, exist_ok=True)
os.makedirs(TEST_IMG_DIR, exist_ok=True)


def build_mapbox_url(lat, lon):
    w, h = IMG_SIZE
    return (
        f"https://api.mapbox.com/styles/v1/mapbox/satellite-v9/static/"
        f"{lon},{lat},{IMG_ZOOM}/"
        f"{w}x{h}"
        f"?access_token={MAPBOX_TOKEN}"
    )


def download_single_image(args):
    """
    Download ONE image safely (used by thread pool)
    """
    prop_id, lat, lon, out_dir = args
    out_path = os.path.join(out_dir, f"{prop_id}.png")

    # Skip if already exists
    if os.path.exists(out_path):
        return True

    if pd.isna(lat) or pd.isna(lon):
        return False

    url = build_mapbox_url(lat, lon)

    try:
        r = requests.get(url, timeout=TIMEOUT)
        if r.status_code == 200:
            # Verify valid image
            img = Image.open(io.BytesIO(r.content))
            img.verify()
            img.close()

            with open(out_path, "wb") as f:
                f.write(r.content)
            return True
        else:
            return False

    except Exception:
        return False


def parallel_download(df, out_dir, max_workers=MAX_WORKERS):
    args_list = [
        (row["id"], row["lat"], row["long"], out_dir)
        for _, row in df.iterrows()
    ]

    success, fail = 0, 0

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(download_single_image, args) for args in args_list]

        for future in tqdm(as_completed(futures), total=len(futures)):
            if future.result():
                success += 1
            else:
                fail += 1

    print(f"✅ Done: Success={success}, Failed={fail}")


# ================= MAIN =================
if __name__ == "__main__":

    print("=== FAST SATELLITE IMAGE DOWNLOADER ===")

    print("\n📥 Downloading TRAIN images")
    train_df = pd.read_excel(TRAIN_PATH)
    parallel_download(train_df, TRAIN_IMG_DIR)

    print("\n📥 Downloading TEST images")
    test_df = pd.read_excel(TEST_PATH)
    parallel_download(test_df, TEST_IMG_DIR)

    print("\n🚀 ALL DOWNLOADS COMPLETE")
