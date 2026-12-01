# Design

Design of Spendly – Personal Budget Planner (report Chapter 4 and Section 5.1). Every diagram is on a white background and uses the same FR, UC and NFR IDs as `Requirements/` and `Test/`. The drafts from the first report are replaced by the corrected versions below.

## architecture/
| File | What it shows | Requirements |
|---|---|---|
| `architecture.png` | Layers of the system: screens, feature modules (Account, Budget, Expense, Goal, Dashboard) and data storage | NFR04, NFR05, NFR06, NFR09 |

## uml/
| File | What it shows | Use case / requirement |
|---|---|---|
| `class-diagram.png` | Classes, attributes and methods, including forecast and goal-estimate methods | FR01–FR20 |
| `sequence-add-expense.png` | Adding an expense, validation and alert | UC08, FR09, FR11, FR08 |
| `sequence-delete-expense.png` | Delete with confirmation | UC10, FR10 |
| `sequence-budget-summary.png` | Allocated, spent and remaining per category | UC07, FR07 |
| `sequence-allocate-budget.png` | Set and allocate budget, reject over-allocation | UC04, UC05, FR05, FR06 |
| `sequence-update-savings.png` | Update savings, mark goal Achieved | UC14, FR15–FR17 |
| `activity-add-expense.png` | Add Expense step by step with both alert levels | UC08, FR08 |
| `activity-allocate.png` | Allocate Budget | UC05, FR06 |
| `activity-savings.png` | Update Savings Progress | UC14, FR17 |
| `activity-forecast.png` | Spending Forecast (3-day minimum, pace warning) | UC19, FR19 |
| `activity-goal_estimate.png` | Goal Completion Estimate (On track / Behind) | UC20, FR20 |
| `activity-project-progress.png` | How the team did the project, by Gantt phase | Report Appendix B |
| `state-saving-goal.png` | Goal moves between Active and Achieved | FR17 |

## ui-ux/
| File | What it shows |
|---|---|
| `navigation.png` | Happy-path navigation between screens (Login → Home Dashboard → budget, expense, goal screens) |
| `wireframes/wireframe-1.png` … `wireframe-7.png` | Low-fidelity layouts, each labelled with the FR and UC it supports; sheet 7 holds the two smart-feature screens |
| `figma-link.md` | Links to the Figma design and the wireframe prototype (set to "anyone with the link can view") |

## Source files
The diagrams were generated from text sources, kept next to the images: Graphviz `.dot` files and Python scripts in `architecture/`, `uml/source/` and `ui-ux/source/`. Edit the source and re-export the PNG when a diagram changes. Do not edit only the PNG.

## Open items
- The high-fidelity Figma screens for Spending Forecast and Goal Estimate are not built yet (wireframe 7 is the design for them).
- The "Coffee Expense Tracking System" diagram does not belong to Spendly and must not be added.
- Tool used for the diagrams: [confirm tool name] (report Table 2.3).
