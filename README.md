# playwright_with_python_pratice

A practice project for Playwright with Python.
# NOTE 
 --browser --> to use for different browser (eg : webkit, firefox, chrome, safari)
 --headed ----> to see the UI part
 pytest filename.py
 pytest -k testcase_name
 pytest -s -k testcase_name  ----> to see the print statement in console
 pytest --numprocesses 2    ----> parallel execution (first execute this command "pip install pytest-xdist")
 and in place of 2 we can also use 'auto' this will use the number of cpu in the machine

# locators 
page.get_by_role() to locate by explicit and implicit accessibility attributes.
get_by_text()
get_by_label()
get_by_placeholder()
get_by_alt_text() to locate am element, usually image, ny its text alternative
get_by_title()
get_by_test_id() to locate an element based on its data-testid attribute (other attribute can be configured

fill() is used to type in the input field.

=== locator by css and xpath only use if above build in doesn't work 
we have filters in css and xpath selector 

# Browser navigation 
page.go_back()
go_forward()
reload()

# results traced 
> pytest --tracing=on
> options we have for this is on, off, retain-on-failure(only keep failure trace and remove successfull one)
> playwright show-trace trace.zip

# sync and async 
sync : step by step manner it will execute the code of lines 
async : it will execute the lines of code in cocurrent manner 
**_from playwright.sync_api import Page_** depending on this we use sync_api or async_api call
![img.png](img.png)

# alerts 
need to start with this then click for awaking the alert 
page.once("dialog", lambda dialog:dialog.accept())  --> accept alert 
page.once("dialog", lambda dialog: dialog.dismiss())   --> cancel alert 
page.once("dialog", lambda dialog: dialog.accept("playwright python course")) --> accept with a message

# backend network service 
want to know which backend service is failing need to adda a library which is urllib
 - _from urllib.parse import urljoin_
 - response = page.request.get(urljoin(page.url, src))

# extensions for playwright 
- selector hub - for locators extraction 
- playwright crx - for recording the test cases and generating code in different languages

# screnscast
where cool tool for giving a demo to business team or client, we can use this to record the test case execution 
and share it with them.

# the timeout landscape 
1. test timeout - @pytest.mark.timeout(10000)  ----> this is for test case level timeout, [pytest] timeout = 10000  ----> this is for pytest.ini level timeout
2. action timeout - page.locator("locator").click(timeout=10000)  ----> this is for action level timeout, page.set_default_timeout(10000)  ----> this is for page level timeout
3. navigation timeout - page.goto("url", timeout=10000)  ----> this is for navigation level timeout, page.set_default_navigation_timeout(10000)  ----> this is for page level navigation timeout
4. expect timeout - expect(page.locator("locator")).to_have_text("text", timeout=10000)  ----> this is for expect level timeout, expect.set_options(10000)  ----> this is for expect level timeout (import expect)
5. page timeout - page.set_default_timeout(10000)  ----> this is for page level timeout
6. explicit wait timeout - page.wait_for_timeout(10000)  ----> this is for explicit wait level timeout

Note : expect timeout default time is 5s
Note : page level timeout overrides the global configuration timeout
Note : wai_for_timeout() is a trap , understand expect can be used for auto waiting timeouts

timeout hierarchy : test timeout > action timeout > page level timeout > navigation timeout > expect timeout > explicit wait timeout

![img_1.png](img_1.png)

# API chaining 
when you post something and want to get the response of that post request and want to use that response in next request,
we can use chaining concept for this.
  ![img_2.png](img_2.png)

# how mock api getting executed 
But JavaScript needs a browser page to execute in.

Think of it like this:
- Playwright = Your teacher.
- Browser = Your classroom.
- Page = Your blackboard.
- JavaScript = What you write on the blackboard.
You cannot ask the blackboard to execute something if you haven't created a classroom.
Browsers have security rules called CORS. These rules control which websites can communicate with which servers.

# pytest fixture 
it helps for the testcase to be avaliable for the other testcases to use it, so that we can avoid code duplication 
and make the code more readable and maintainable.

# pytest html report 
- pytest test/test_browser_context.py --html=reports/report.html --self-contained-html
- to generate automatic test reports for every execution you do just add a file pytest.ini and add the this inside.
> [pytest]
> addopts = --html=reports/report.html --self-contained-html
- conftest.py to change the report name dynamically based on the date and time of execution.

# pytest marker 
- sanity: a small set of basic checks to confirm the application is working.
- smoke: critical tests that verify the main features after a build or deployment.
- regression: a broader suite that checks existing functionality after changes.
- skip(reason = "reason for skipping") : to skip the test case execution
- skipif(condition, reason = "reason for skipping") : to skip the test case execution based on a condition
- xfail(reason = "reason for skipping") : to skip the test case execution and mark it as expected failure, if reported 
a bug in the application and want to skip the test case execution until the bug is fixed, we can use this marker
> 'pytest -m smoke' or 'pytest -m "smoke or regression"'

# what is Page Object Model (POM) ?
Page Object Model (POM) is a design pattern in test automation that creates an object 
repository for web UI elements. It helps in reducing code duplication and 
improves test maintenance. In POM, each web page of the application is represented by a 
separate class, and the elements on that page are defined as variables within that class. 
The actions that can be performed on those elements are defined as methods within 
the same class. This way, if the UI changes, only the page class needs to be updated, 
and the test scripts remain unaffected. POM enhances code readability, maintainability, 
and reusability, making it easier to manage and scale automated tests.