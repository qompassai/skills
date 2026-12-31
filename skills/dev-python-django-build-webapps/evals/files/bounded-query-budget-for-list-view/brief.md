# Bounded query budget for a list view

This Django list view renders correctly but issues more queries as the page grows (an N+1 pattern through a related field). Bring it inside the stated budget — a fixed query count independent of page size — using ORM selection (select_related / prefetch_related) and pagination, and prove the count with a test that asserts it.
