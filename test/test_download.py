import os
from playwright.sync_api import Page, expect

def test_verify_download(page: Page):
    page.goto("https://practice-automation.com/file-download/")
    page.wait_for_timeout(2000)
    with page.expect_download() as download_info:
        page.get_by_role("link",name="Download", exact=True).first.click()
    print("Download) Info: ", download_info.value)
    download = download_info.value

    #============ filename assertion
    download_path = os.path.join(os.getcwd(), download.suggested_filename)
    #getcwd() -> get current working directory
    download.save_as(download_path)
    expected_name = "test.pdf"
    assert download.suggested_filename == expected_name

    # ============ extension assertion
    file_name_only, file_extension = os.path.splitext(download.suggested_filename)
    assert file_extension == ".pdf"

    # ============ size assertion
    file_size_in_bytes = os.path.getsize(download_path)
    size_in_kb = round(file_size_in_bytes / 1024,2)
    expected_size_in_kb = 205.74
    assert size_in_kb == expected_size_in_kb
