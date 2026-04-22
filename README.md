# Cura-Healthcare-Service-Automation-Testing
Cura Healthcare Service Automation Testing
Domain: https://katalon-demo-cura.herokuapp.com/

Project Overview

This project contains automated tests for the Cura Healthcare Service demo application using Selenium WebDriver and Python with Pytest as the test runner. The purpose is to verify core functionalities of the web application, including login, appointment booking, and confirmation.

Tested Features
1. Login Flow

Navigate to login page via “Make Appointment” button on home page.

Enter valid username and password.

Verify that login is successful by checking the presence of the appointment booking section.

2. Appointment Booking Flow

After logging in, navigate to appointment page.

Select facility from dropdown (e.g., Tokyo CURA Healthcare Center).

Select hospital readmission checkbox.

Select program (Medicare, Medicaid, or None).

Enter visit date and comments.

Submit the appointment.


Verify confirmation page loads and displays correct confirmation title.

