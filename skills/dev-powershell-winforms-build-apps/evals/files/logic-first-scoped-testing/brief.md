# Logic-first scoped testing

This WinForms tool's testable logic sits inside its event handlers, so the gate cannot reach it without driving the form. Restructure it into the three-part scaffold (logic, form construction, handlers) and put Pester tests on the separated logic, leaving the handlers as thin calls into it.
