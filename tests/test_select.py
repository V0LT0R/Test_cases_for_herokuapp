from pages.herokuapp_pages import HerokuDropdownPage


def test_select_dropdown_option(driver):
    page = HerokuDropdownPage(driver)
    page.open(HerokuDropdownPage.URL)

    page.select_option_by_text("Option 2")
    assert page.selected_text() == "Option 2"
