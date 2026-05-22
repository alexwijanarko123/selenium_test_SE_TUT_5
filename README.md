# Automation Testing Software Engineering Tutorial Session 5

```gherkin
Feature: User Login Functionality
  As a user
  I want to be able to log into the herokuapp website
  So that I can access the secure area

  Background:
    Given the user is on the login page "https://the-internet.herokuapp.com/login"

  Scenario: 1. Username Benar dan Password Benar
    When the user enters username "tomsmith"
    And the user enters password "SuperSecretPassword!"
    And the user clicks on the login button
    Then the user should be redirected to the secure area page
    And a success message "You logged into a secure area!" should be displayed

  Scenario: 2. Username Benar dan Password Salah
    When the user enters username "tomsmith"
    And the user enters password "WrongPassword123"
    And the user clicks on the login button
    Then the user should see an error message "Your username is invalid!"
