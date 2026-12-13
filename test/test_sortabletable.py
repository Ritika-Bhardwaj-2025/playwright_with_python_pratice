from playwright.sync_api import Page, expect


def test_sortablewebtable(page: Page):
    page.goto("https://practice-automation.com/tables/")
    table = page.locator("table").nth(1)
    rows = table.locator("tr")
    expect(rows).to_have_count(11)
    expect(rows.first).to_be_visible()
    page.get_by_text("Population (million)", exact=True).click()
    population_list = []
    for i in range(1, rows.count()):
        cells = rows.nth(i).locator("td")
        population_list.append(float(cells.nth(2).inner_text().replace(",", "")))
    print(population_list)
    expected_sorted_list = sorted(population_list)
    assert population_list == expected_sorted_list, "The population list is not sorted in ascending order."