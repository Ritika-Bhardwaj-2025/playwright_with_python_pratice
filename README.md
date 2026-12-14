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