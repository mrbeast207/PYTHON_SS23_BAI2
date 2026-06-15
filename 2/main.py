from disk_manager import (
    calculate_disk_blocks
)

from io_helper import (
    safe_create_dir
)

from time_validator import (
    parse_and_inspect_date
)

raw_files = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500,
        "duration_sec": 180,
        "upload_at": "2026-06-10"
    },
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145,
        "upload_at": "2026-06-31"
    },
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200,
        "duration_sec": 15,
        "upload_at": "2026-05-15"
    }
]
def determine_media_type(filename):

    if filename.lower().endswith(".mp3"):
        return "audio"

    if filename.lower().endswith(".mp4"):
        return "video"

    return "unknown"
def main():
    total_files = len(raw_files)
    success_count = 0
    print(
        "======== HỆ THỐNG QUẢN LÝ "
        "LƯU TRỮ RIKKEI MEDIA ======"
    )
    safe_create_dir("media_vault")
    print(
        "[SYSTEM] Kiểm tra hạ tầng "
        "lưu trữ... Hoàn tất."
    )
    for media_file in raw_files:

        filename = media_file["filename"]

        upload_date = parse_and_inspect_date(
            media_file["upload_at"]
        )

        print(f"[TỆP TIN: {filename}]")

        if upload_date is None:

            print(
                " + Trạng thái phân loại: "
                "🔴 THẤT BẠI "
                f"(Lỗi: Định dạng ngày upload "
                f"'{media_file['upload_at']}' "
                "không tồn tại)"
            )

            print()
            continue

        media_type = determine_media_type(
            filename
        )

        storage_path = (
            f"media_vault/"
            f"{upload_date.year}/"
            f"{media_type}"
        )

        safe_create_dir(storage_path)

        disk_blocks = calculate_disk_blocks(
            media_file["size_bytes"]
        )

        print(
            f" + Dung lượng thực tế: "
            f"{media_file['size_bytes']:,} Bytes"
        )

        print(
            f" + Số khối phân vùng "
            f"(4KB Block): "
            f"{disk_blocks} Blocks"
        )

        print(
            " + Trạng thái phân loại: "
            f"🟢 HỢP LỆ "
            f"(Lưu trữ vào thư mục "
            f"'{media_type}')"
        )

        print()

        success_count += 1

    print("=" * 56)

    print(
        f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý "
        f"{success_count}/{total_files} "
        f"tệp tin thành công. "
        f"Hệ thống ổn định."
    )


if __name__ == "__main__":
    main()