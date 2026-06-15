from datetime import datetime
def parse_and_inspect_date(date_str):
    """
    Kiểm tra dữ liệu ngày tháng.
    Trả về datetime nếu hợp lệ,
    trả về None nếu không hợp lệ.
    """

    try:
        return datetime.strptime(
            date_str,
            "%Y-%m-%d"
        )
    except ValueError:
        print(
            f"[WARNING] Định dạng ngày upload "
            f"'{date_str}' không tồn tại."
        )
        return None