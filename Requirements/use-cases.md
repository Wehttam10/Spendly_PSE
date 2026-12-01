# Use case descriptions

## UC01 Register Account
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows a new student to create a Spendly account.
- **Trigger:** The student selects Register on the Log In screen.
- **Precondition:** The app is installed and the student has no account.
- **Main flow:**
  - 1. The student selects Register.
  - 2. The system shows the registration form.
  - 3. The student enters name, email and password and submits.
  - 4. The system validates the input and creates the account.
  - 5. The system shows a success message and opens the Log In screen.
- **Alternative flow:**
  - 3a. A field is empty or the email format is invalid: the system highlights the field and shows an error message.
  - 4a. The email is already registered: the system shows “Email already in use” and asks for another email.
- **Business rules:** Each email can be registered once. The password is stored only in hashed form (NFR05). Required fields: name, email, password.
- **Postcondition:** A new account exists and the student can log in.
- **Requirements:** FR01, NFR05, NFR10

## UC02 Log In
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows a registered student to access their own financial data.
- **Trigger:** The student opens the app or selects Log In.
- **Precondition:** The student has a registered account.
- **Main flow:**
  - 1. The student enters email and password.
  - 2. The student selects Log In.
  - 3. The system verifies the credentials.
  - 4. The system opens the Home Dashboard.
- **Alternative flow:**
  - 3a. The credentials are wrong: the system shows “Incorrect email or password” and the student can try again.
- **Business rules:** No financial data is shown before a successful login (NFR05). A student can only see their own data (NFR06).
- **Postcondition:** The student is logged in and can use all features.
- **Requirements:** FR02, NFR05, NFR06

## UC03 Log Out
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows a logged-in student to end the session.
- **Trigger:** The student selects Log Out on the Home Dashboard.
- **Precondition:** The student is logged in.
- **Main flow:**
  - 1. The student selects Log Out.
  - 2. The system ends the session.
  - 3. The system opens the Log In screen.
- **Alternative flow:**
  - None.
- **Business rules:** After logout, going back must not show any financial data (NFR05, NFR06).
- **Postcondition:** The session has ended and the Log In screen is shown.
- **Requirements:** FR02, NFR05, NFR06

## UC04 Set Monthly Budget
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows the student to set the total amount available for spending in a month.
- **Trigger:** The student selects Budget Planner.
- **Precondition:** The student is logged in.
- **Main flow:**
  - 1. The student selects Budget Planner.
  - 2. The system shows the current month and the budget form.
  - 3. The student enters the total monthly budget.
  - 4. The system validates the amount.
  - 5. The system saves the budget.
  - 6. The system runs UC05 Allocate Budget to Categories («include») and opens its screen.
- **Alternative flow:**
  - 3a. A budget already exists for the month: the system shows it and the student can edit the amount.
  - 4a. The amount is empty, zero, negative or not a number: the system shows an error message and asks for a valid amount.
- **Business rules:** The amount must be a number greater than 0. There is one total budget per month.
- **Postcondition:** The monthly budget is saved.
- **Requirements:** FR03, NFR10

## UC05 Allocate Budget to Categories
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows the student to divide the monthly budget among expense categories.
- **Trigger:** UC04 reaches the allocation step, or the student opens Allocate Budget from the Budget Planner.
- **Precondition:** A monthly budget has been set.
- **Main flow:**
  - 1. The system shows the category list and the unallocated balance.
  - 2. The student enters an amount for each category.
  - 3. The system recalculates the unallocated balance after each entry.
  - 4. The student selects Save.
  - 5. The system checks that the total allocated amount does not exceed the monthly budget.
  - 6. The system saves the allocations and shows the Budget Summary.
- **Alternative flow:**
  - 2a. A needed category does not exist: the student opens UC06 Manage Categories and then returns.
  - 5a. The total allocated amount exceeds the monthly budget (FR06): the system rejects the entry, shows an error message with the excess amount and keeps the previously saved values.
- **Business rules:** Total allocation ≤ monthly budget. Each allocation is for one category in one month and must be a number ≥ 0.
- **Postcondition:** The allocation per category is saved.
- **Requirements:** FR05, FR06, NFR10

## UC06 Manage Categories
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows the student to create, edit and delete expense categories.
- **Trigger:** The student selects Manage Categories (from Allocate Budget or the menu).
- **Precondition:** The student is logged in.
- **Main flow:**
  - 1. The student selects Manage Categories.
  - 2. The system shows the list of categories.
  - 3. The student selects Add, Edit or Delete and enters or confirms the category name.
  - 4. The system validates the change and saves it.
  - 5. The system shows the updated list.
- **Alternative flow:**
  - 4a. The name is empty or already used: the system shows an error message and does not save.
  - 3a. The student deletes a category: the system asks for confirmation first; if the category has recorded expenses the system refuses and shows a message.
- **Business rules:** Category names must be unique per student. A category with recorded expenses cannot be deleted.
- **Postcondition:** The category list is updated.
- **Requirements:** FR04, NFR10

## UC07 View Budget Summary
- **Actor:** Student
- **Priority:** Must
- **Description:** Shows how much of the budget is allocated, spent and remaining for each category.
- **Trigger:** The student selects Budget Summary.
- **Precondition:** A budget and a category allocation exist.
- **Main flow:**
  - 1. The student selects Budget Summary.
  - 2. The system retrieves the budget and the expenses of the month.
  - 3. The system displays the allocated, spent and remaining amount for each category and in total.
- **Alternative flow:**
  - 2a. No budget exists for the month: the system shows a message with a link to Set Monthly Budget.
- **Business rules:** Remaining = allocated − spent for each category. The spending forecast (UC19) is shown on the same screen.
- **Postcondition:** The student has seen the current budget status.
- **Requirements:** FR07

## UC08 Add Expense
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows the student to record a daily expense.
- **Trigger:** The student selects Add Expense.
- **Precondition:** The student is logged in and at least one category exists.
- **Main flow:**
  - 1. The student selects Add Expense.
  - 2. The system shows the expense form.
  - 3. The student enters the amount, selects a category and a date, and optionally adds a note.
  - 4. The student selects Save.
  - 5. The system validates the input and saves the expense.
  - 6. The system updates the spent and remaining amount of that category (extension point: UC12 Receive Budget Alert).
  - 7. The system shows a confirmation.
- **Alternative flow:**
  - 5a. The amount or category is missing, or the amount is not a positive number: the system shows an error message and does not save.
  - 6a. The expense takes the category to 80% or more of its allocation: UC12 Receive Budget Alert extends this use case before step 7.
- **Business rules:** Amount must be a number greater than 0. The expense is saved first; the balance is updated only after the save succeeds.
- **Postcondition:** The expense is stored and the category balance is updated.
- **Requirements:** FR09, FR11, NFR10

## UC09 Edit Expense
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows the student to correct a recorded expense.
- **Trigger:** The student selects Edit on an expense in the Expense History.
- **Precondition:** At least one expense has been recorded.
- **Main flow:**
  - 1. The student opens the Expense History and selects an expense.
  - 2. The student selects Edit.
  - 3. The student changes the details and selects Save.
  - 4. The system validates the input.
  - 5. The system saves the change and recalculates the category balance.
  - 6. The system shows the updated list.
- **Alternative flow:**
  - 4a. The edited values are invalid: the system shows an error message and keeps the old values.
- **Business rules:** The same validation rules as UC08 apply.
- **Postcondition:** The expense is updated and all totals are recalculated.
- **Requirements:** FR10, FR11, NFR10

## UC10 Delete Expense
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows the student to remove a recorded expense.
- **Trigger:** The student selects Delete on an expense in the Expense History.
- **Precondition:** At least one expense has been recorded.
- **Main flow:**
  - 1. The student opens the Expense History and selects an expense.
  - 2. The student selects Delete.
  - 3. The system asks for confirmation.
  - 4. The student confirms.
  - 5. The system deletes the expense and recalculates the category balance.
  - 6. The system shows the updated list.
- **Alternative flow:**
  - 4a. The student cancels the confirmation: the system keeps the expense unchanged.
- **Business rules:** An expense is never deleted without confirmation.
- **Postcondition:** The expense is removed and all totals are recalculated.
- **Requirements:** FR10, FR11

## UC11 View Expense History
- **Actor:** Student
- **Priority:** Should
- **Description:** Shows past expenses and lets the student filter them.
- **Trigger:** The student selects Expense History.
- **Precondition:** The student is logged in.
- **Main flow:**
  - 1. The student selects Expense History.
  - 2. The system displays expenses in date order, newest first, with the daily and monthly totals.
  - 3. The student optionally filters by category or date range.
  - 4. The system shows the filtered list.
- **Alternative flow:**
  - 2a. No expenses are recorded: the system shows an empty-state message with an Add Expense button.
  - 4a. No expense matches the filter: the system shows “No results found”.
- **Business rules:** Totals are recalculated for the filtered list.
- **Postcondition:** The student has seen the requested expense records.
- **Requirements:** FR12, FR13

## UC12 Receive Budget Alert
- **Actor:** Student
- **Priority:** Should
- **Description:** Warns the student when spending in a category is close to or over its allocation.
- **Trigger:** An expense has just been saved (extension of UC08).
- **Precondition:** The expense belongs to a category that has an allocation.
- **Main flow:**
  - 1. The system calculates usage = category spent ÷ category allocation × 100.
  - 2. If usage is 80% or more and not above 100%, the system shows a warning with the remaining amount.
  - 3. If usage is above 100%, the system shows an over-budget message with the excess amount.
  - 4. The student acknowledges the message.
- **Alternative flow:**
  - 1a. Usage is below 80%: no alert is shown.
- **Business rules:** One rule is used everywhere: below 80% no alert; 80% to 100% warning; above 100% over-budget. A category without an allocation gives no alert. The alert does not use colour alone (NFR08).
- **Postcondition:** The student is aware of their budget status.
- **Requirements:** FR08, NFR02, NFR08

## UC13 Create Financial Goal
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows the student to set a savings goal.
- **Trigger:** The student selects Add Goal on the Goals screen.
- **Precondition:** The student is logged in.
- **Main flow:**
  - 1. The student selects Financial Goals, then Add Goal.
  - 2. The student enters the goal name, target amount and target date.
  - 3. The student selects Save.
  - 4. The system validates the input and saves the goal.
  - 5. The system shows the new goal with 0% progress.
- **Alternative flow:**
  - 3a. A field is empty, the amount is not positive, or the date is in the past: the system shows an error message and does not save.
- **Business rules:** Target amount > 0. Target date must be today or a future date.
- **Postcondition:** A new goal is saved with status Active.
- **Requirements:** FR14, NFR10

## UC14 Update Savings Progress
- **Actor:** Student
- **Priority:** Must
- **Description:** Allows the student to add money saved towards a goal.
- **Trigger:** The student selects Add Savings on a goal.
- **Precondition:** At least one goal exists.
- **Main flow:**
  - 1. The student selects a goal, then Add Savings, and enters the amount.
  - 2. The system validates the amount and adds it to the saved total.
  - 3. The system recalculates the percentage and the remaining amount.
  - 4. The system displays the updated progress.
- **Alternative flow:**
  - 2a. The amount is invalid: the system shows an error message.
  - 3a. The saved amount reaches or passes the target: the system marks the goal as Achieved and shows a congratulation message.
- **Business rules:** Saving amount must be a number greater than 0. Percentage = saved ÷ target × 100.
- **Postcondition:** The saved amount and progress of the goal are updated.
- **Requirements:** FR15, FR16, FR17, NFR10

## UC15 View Goal Progress
- **Actor:** Student
- **Priority:** Must
- **Description:** Shows how close the student is to each savings goal.
- **Trigger:** The student selects Financial Goals.
- **Precondition:** At least one goal exists.
- **Main flow:**
  - 1. The student selects Financial Goals.
  - 2. The system lists each goal with the amount saved, the target, the remaining amount, the percentage and the target date.
  - 3. The student may select a goal to see its details.
  - 4. The system runs UC20 Estimate Goal Completion («include») and shows the result on the goal detail.
- **Alternative flow:**
  - 2a. No goal exists: the system shows an empty-state message with an Add Goal button.
- **Business rules:** Remaining = target − saved (never below 0).
- **Postcondition:** The student has seen the progress of the goals.
- **Requirements:** FR16, FR20

## UC16 Edit Financial Goal
- **Actor:** Student
- **Priority:** Should
- **Description:** Allows the student to change the name, target amount or target date of a goal.
- **Trigger:** The student selects Edit on the goal detail screen.
- **Precondition:** At least one goal exists.
- **Main flow:**
  - 1. The student opens a goal and selects Edit.
  - 2. The student changes the details and selects Save.
  - 3. The system validates the input.
  - 4. The system saves the change and recalculates the progress and status.
  - 5. The system shows the updated goal.
- **Alternative flow:**
  - 3a. The values are invalid: the system shows an error message and keeps the old values.
- **Business rules:** Same validation as UC13. If saved amount ≥ the new target the goal becomes Achieved; if it is below, the goal becomes Active.
- **Postcondition:** The goal is updated.
- **Requirements:** FR17, NFR10

## UC17 Delete Financial Goal
- **Actor:** Student
- **Priority:** Should
- **Description:** Allows the student to remove a goal.
- **Trigger:** The student selects Delete on the goal detail screen.
- **Precondition:** At least one goal exists.
- **Main flow:**
  - 1. The student opens a goal and selects Delete.
  - 2. The system asks for confirmation.
  - 3. The student confirms.
  - 4. The system deletes the goal and shows the updated goal list.
- **Alternative flow:**
  - 3a. The student cancels: the system keeps the goal unchanged.
- **Business rules:** A goal is never deleted without confirmation.
- **Postcondition:** The goal is removed.
- **Requirements:** FR17

## UC18 View Dashboard
- **Actor:** Student
- **Priority:** Should
- **Description:** Gives the student a single overview of their finances.
- **Trigger:** The student logs in or selects Home.
- **Precondition:** The student is logged in.
- **Main flow:**
  - 1. The student logs in or selects Home.
  - 2. The system retrieves the current month budget, recent expenses and goals.
  - 3. The system displays the budget summary, the latest expenses and the goal progress, with shortcuts to Add Expense, Budget Planner and Goals.
- **Alternative flow:**
  - 2a. There is no data yet: the system shows a getting-started message.
- **Business rules:** The dashboard only displays data; it does not change any data.
- **Postcondition:** The student has an overview and can move to any feature.
- **Requirements:** FR18

## UC19 View Spending Forecast
- **Actor:** Student
- **Priority:** Should
- **Description:** Smart feature: estimates month-end spending per category and warns when a category is on pace to exceed its allocation.
- **Trigger:** The student opens the Budget Summary.
- **Precondition:** A budget with allocations exists and at least 3 days of the month have passed.
- **Main flow:**
  - 1. The student opens the Budget Summary.
  - 2. For each category the system calculates the daily average = spent so far ÷ days passed.
  - 3. The system calculates the projected month-end spending = daily average × days in the month.
  - 4. The system compares the projection with the allocation.
  - 5. The system shows the projection for each category and a spending-pace warning for every category whose projection is above its allocation.
- **Alternative flow:**
  - 2a. Fewer than 3 days have passed: the system shows “Not enough data yet”.
  - 2b. A category has no allocation: the system skips it.
- **Business rules:** Projection is an estimate, shown as “may reach”. The warning uses text and an icon, not colour alone.
- **Postcondition:** The student knows which categories are likely to overspend.
- **Requirements:** FR19

## UC20 Estimate Goal Completion
- **Actor:** Student
- **Priority:** Should
- **Description:** Smart feature: shows the monthly saving needed to reach a goal on time and the estimated completion date.
- **Trigger:** Included by UC15 View Goal Progress.
- **Precondition:** At least one active goal exists.
- **Main flow:**
  - 1. The system reads the remaining amount, the target date and the saving history of the goal.
  - 2. The system calculates the suggested monthly saving = remaining amount ÷ months left (at least 1 month).
  - 3. The system calculates the average monthly saving = saved amount ÷ months since the first saving.
  - 4. The system calculates the estimated completion date from the remaining amount and the average monthly saving.
  - 5. The system marks the goal On track if the estimate is on or before the target date, otherwise Behind.
- **Alternative flow:**
  - 3a. No saving has been added yet: the system shows only the suggested monthly saving and “Add savings to see an estimate”.
  - 1a. The goal is Achieved: the system shows Achieved and no estimate.
- **Business rules:** Months left = days until target date ÷ 30. Values are shown rounded up to the next whole ringgit.
- **Postcondition:** The student sees the suggested saving and the status of the goal.
- **Requirements:** FR20
