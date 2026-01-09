from pages.herokuapp_pages import HerokuHoversPage, HerokuDragDropPage


def test_actions_hover(driver):
    page = HerokuHoversPage(driver)
    page.open(HerokuHoversPage.URL)

    page.hover_first_avatar()
    assert "name:" in page.first_caption_text().lower()


def test_actions_drag_and_drop(driver):
    page = HerokuDragDropPage(driver)
    page.open(HerokuDragDropPage.URL)

    before_a, before_b = page.header_a(), page.header_b()
    page.drag_a_to_b()

    # На этом сайте drag&drop иногда зависит от браузера,
    # но обычно в Chrome работает. Проверим, что заголовки поменялись местами.
    after_a, after_b = page.header_a(), page.header_b()
    assert (before_a, before_b) != (after_a, after_b)
