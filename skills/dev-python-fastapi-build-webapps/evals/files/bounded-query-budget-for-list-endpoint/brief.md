# Bounded query budget for a list endpoint

This FastAPI list endpoint returns the right shape but issues more queries as the page grows (an N+1 pattern through a related field). Bring it inside the stated budget — a fixed query count independent of page size — in the service layer, keep the Pydantic response model unchanged, and prove the count with a TestClient test that asserts it.
