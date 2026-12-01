# Requirements

Spendly – Personal Budget Planner. The requirements below match the report (Chapter 3), the use cases and the traceability matrix in `Test/`.

## 1. Stakeholders

| No | Stakeholder | Type | Role and main interest |
|---|---|---|---|
| 1 | University students | Primary user | Use Spendly daily to plan a budget, record expenses and track goals |
| 2 | Project team (analyst, designer, developer, tester) | Internal | Define, design, prototype and test the system |
| 3 | Lecturer | Evaluator | Reviews the documents and prototype against the assignment criteria |
| 4 | Future maintainer | Secondary | Would extend Spendly after the prototype stage |

Only the student operates the app, so the student is the only actor in the use case model.

## 2. How the requirements were gathered

- Problem statement and objectives (report Sections 1.4–1.5)
- Team brainstorming in the Meet step of the Agile cycle
- Review of existing budget apps (Spendee, YNAB) and the literature (see report References)
- No survey or interviews were done. Do not claim any.

## 3. Functional requirements (MoSCoW priority)

| ID | Requirement | Priority |
|---|---|---|
| FR01 | The system shall allow a new user to register with name, email and password. | Must |
| FR02 | The system shall allow a registered user to log in and log out. | Must |
| FR03 | The system shall allow the user to set a total budget for a month. | Must |
| FR04 | The system shall allow the user to create, edit and delete expense categories. | Must |
| FR05 | The system shall allow the user to allocate part of the monthly budget to each category. | Must |
| FR06 | The system shall prevent the total allocation from exceeding the monthly budget and show an error message if it does. | Must |
| FR07 | The system shall show the allocated, spent and remaining amount for each category. | Must |
| FR08 | The system shall warn the user when spending in a category reaches 80% or more of its allocation, and show an over-budget message when it exceeds 100%. | Should |
| FR09 | The system shall allow the user to record an expense with amount, category, date and optional note. | Must |
| FR10 | The system shall allow the user to edit or delete an expense. | Must |
| FR11 | The system shall update the category’s remaining amount whenever an expense is added, edited or deleted. | Must |
| FR12 | The system shall show the expense history in date order and allow filtering by category and date range. | Should |
| FR13 | The system shall show total spending per day and per month. | Should |
| FR14 | The system shall allow the user to create a savings goal with name, target amount and target date. | Must |
| FR15 | The system shall allow the user to add a saving amount to a goal. | Must |
| FR16 | The system shall show each goal’s saved amount, remaining amount and percentage. | Must |
| FR17 | The system shall allow the user to edit or delete a goal and mark it achieved when the saved amount reaches the target. | Should |
| FR18 | The system shall show a dashboard with the month’s budget, recent expenses and goal progress. | Should |
| FR19 | The system shall estimate each category’s month-end spending as (spent so far ÷ days passed) × days in the month, rounded to RM 0.01, and warn when the estimate is above the allocation; otherwise the category is shown as On pace. At least 3 days of data are needed; with fewer days it shows “Not enough data yet”. | Should |
| FR20 | The system shall show, for each active goal, the suggested monthly saving (remaining amount ÷ months left, at least 1 month, rounded up to the next ringgit) and the estimated completion date based on the average monthly saving. The goal is marked On track if the estimate is on or before the target date, otherwise Behind. | Should |

## 4. Non-functional requirements

| ID | Category | Requirement | Priority |
|---|---|---|---|
| NFR01 | Usability | A first-time student can add an expense within 3 clicks from Home without a manual. | Must |
| NFR02 | Usability | Navigation, labels and colours are consistent; every action shows a success or error message within 1 second. | Must |
| NFR03 | Performance | Each screen loads and each save responds within 2 seconds. | Should |
| NFR04 | Reliability | Data is kept after the app restarts and totals are always correct. | Must |
| NFR05 | Security | Passwords are stored as hashes and login is required before any financial data is shown. | Must |
| NFR06 | Privacy | Each user sees only their own data; no bank details are collected. | Must |
| NFR07 | Compatibility | The app displays correctly on 360×800, 390×844 and 412×915 pixel screens. | Should |
| NFR08 | Accessibility | Text contrast is at least 4.5:1 (WCAG 2.1 AA); warnings do not rely on colour alone. | Could |
| NFR09 | Maintainability | One module per feature (Account, Budget, Expense, Goal, Dashboard). | Should |
| NFR10 | Validation | Invalid input is rejected: empty field, negative or non-numeric amount, past target date. | Must |

**Won't have:** bank linking, online payments, multiple currencies, shared budgets.

## 5. Use cases

Diagram: `use-case-diagram/` (`figure-3.1-use-case-diagram.png` is the old export; `use-case-diagram-v2.png` matches these 20 use cases). Full descriptions (actor, trigger, preconditions, main flow, alternative flows, postconditions, related requirements): `use-cases.md`.

| ID | Use case | Related requirements |
|---|---|---|
| UC01 | Register Account | FR01, NFR05, NFR10 |
| UC02 | Log In | FR02, NFR05, NFR06 |
| UC03 | Log Out | FR02, NFR05, NFR06 |
| UC04 | Set Monthly Budget | FR03, NFR10 |
| UC05 | Allocate Budget to Categories | FR05, FR06, NFR10 |
| UC06 | Manage Categories | FR04, NFR10 |
| UC07 | View Budget Summary | FR07 |
| UC08 | Add Expense | FR09, FR11, NFR10 |
| UC09 | Edit Expense | FR10, FR11, NFR10 |
| UC10 | Delete Expense | FR10, FR11 |
| UC11 | View Expense History | FR12, FR13 |
| UC12 | Receive Budget Alert | FR08, NFR02, NFR08 |
| UC13 | Create Financial Goal | FR14, NFR10 |
| UC14 | Update Savings Progress | FR15, FR16, FR17, NFR10 |
| UC15 | View Goal Progress | FR16, FR20 |
| UC16 | Edit Financial Goal | FR17, NFR10 |
| UC17 | Delete Financial Goal | FR17 |
| UC18 | View Dashboard | FR18 |
| UC19 | View Spending Forecast | FR19 |
| UC20 | Estimate Goal Completion | FR20 |

## 6. Rules to keep consistent

- Alert rule (FR08): below 80% no alert, 80% to 100% warning, above 100% over-budget.
- Every use case ID and requirement ID must match the traceability matrix in `Test/`.
- Tool used for the use case diagram: [confirm tool name].
