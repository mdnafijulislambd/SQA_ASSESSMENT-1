from login_page import login


def test_case_1(page):
    
    # 1. LOGIN
    login(page, "standard_user", "secret_sauce")
    assert "inventory" in page.url, "Login failed or URL mismatch"

    # 2. SORT LOW → HIGH
    page.locator("//select[@data-test='product-sort-container']").select_option("lohi")

    prices = page.locator("//div[@data-test='inventory_item_price']").all_inner_texts()
    prices_float = []
    for p in prices:
        clean_price = p.replace("$", "")
        num = float(clean_price)
        prices_float.append(num)
    assert prices_float == sorted(prices_float), "Products not sorted by price low → high"

    # 3. ADD 3 PRODUCTS
    add_buttons = page.locator("//button[contains(text(),'Add to cart')]")
    for i in range(3):
        add_buttons.nth(i).click()
        badge = page.locator("//*[@data-test='shopping-cart-badge']")
        assert badge.inner_text() == str(i + 1)

    # 4. CART PAGE
    page.locator("//*[@data-test='shopping-cart-link']").click()
    assert "cart" in page.url, "Did not navigate to cart page"

    cart_items = page.locator("//div[@class='cart_item']")
    assert cart_items.count() == 3, "Cart does not have 3 items"

    # 5. REMOVE ITEM (second product)
    remove_button = cart_items.nth(1).locator("//button[contains(text(),'Remove')]")
    remove_button.click()
    assert cart_items.count() == 2, "Cart does not have 2 items after removal"

    # 6. CHECKOUT
    page.locator("//button[@id='checkout']").click()
    assert "checkout-step-one" in page.url, "Did not reach checkout step 1"

    # 7. USER INFO
    page.locator("//input[@id='first-name']").fill("nafijul")
    page.locator("//input[@id='last-name']").fill("islam")
    page.locator("//input[@id='postal-code']").fill("1704")
    page.locator("//input[@id='continue']").click()
    assert "checkout-step-two" in page.url, "Did not reach checkout step 2"

    # 8. OVERVIEW CHECK
    overview_items = page.locator("//div[@class='cart_item']")
    assert overview_items.count() == 2, "Overview page does not show 2 items"

    subtotal = page.locator("//div[@data-test='subtotal-label']")
    tax = page.locator("//div[@data-test='tax-label']")
    total = page.locator("//div[@data-test='total-label']")

    assert subtotal.is_visible(), "Subtotal not visible"
    assert tax.is_visible(), "Tax not visible"
    assert total.is_visible(), "Total not visible"

    assert "Item total" in subtotal.inner_text(), "Subtotal text incorrect"
    assert "Tax" in tax.inner_text(), "Tax text incorrect"
    assert "Total" in total.inner_text(), "Total text incorrect"

    # 9. FINISH ORDER
    page.locator("//button[@id='finish']").click()
    assert "checkout-complete" in page.url, "Did not navigate to order complete page"

    success_msg = page.locator("//h2[@class='complete-header']")
    assert success_msg.is_visible(), "Success message not visible"
    assert success_msg.inner_text() == "Thank you for your order!", "Success message text incorrect"

    # 10. BACK HOME
    page.locator("//button[@id='back-to-products']").click()
    assert "inventory" in page.url, "Did not return to inventory page"

    cart_badge = page.locator("//*[@class='shopping_cart_badge']")
    assert cart_badge.count() == 0, "Cart badge still visible after completing order"






def test_case_2(page):
    # 1. LOGIN
    login(page, "standard_user", "secret_sauce")
    assert "inventory" in page.url

    # 2. GET ADD BUTTONS
    add_buttons = page.locator("//button[contains(text(),'Add to cart')]")
    assert add_buttons.count() == 6

    # 3. ADD ALL PRODUCTS
    for i in range(6):
        add_buttons = page.locator("//button[contains(text(),'Add to cart')]")
        add_buttons.nth(0).click()

        badge = page.locator("//*[@class='shopping_cart_badge']")
        assert badge.inner_text() == str(i + 1)

    # 4. GO TO CART
    page.locator("//*[@data-test='shopping-cart-link']").click()
    assert "cart" in page.url

    # 5. VERIFY CART ITEMS
    cart_items = page.locator("//div[@class='cart_item']")
    assert cart_items.count() == 6

    # 6. REMOVE PRODUCTS ONE BY ONE
    for i in range(6):
        remove_button = page.locator("//div[@class='cart_item']").first.locator("//button[contains(text(),'Remove')]")
        remove_button.click()

        remaining = 6 - (i + 1)
        badges = page.locator("//*[@class='shopping_cart_badge']")
        if remaining > 0:
            assert badges.inner_text() == str(remaining)
        else:
            assert badges.count() == 0

    # 7. VERIFY CART EMPTY
    cart_items_after = page.locator("//div[@class='cart_item']")
    assert cart_items_after.count() == 0

    # 8. CONTINUE SHOPPING
    page.locator("//button[@id='continue-shopping']").click()
    assert "inventory" in page.url

    # 9. VERIFY ALL PRODUCTS BACK
    add_buttons_after = page.locator("//button[contains(text(),'Add to cart')]")
    assert add_buttons_after.count() == 6

    # 10. VERIFY BADGE IS GONE
    badge_after = page.locator("//span[@class='shopping_cart_badge']")
    assert badge_after.count() == 0