# API Authentication

401 Unauthorized happens when:

- Invalid API key
- Expired token
- Missing Authorization header

Resolution:

1. Verify API key
2. Generate new token
3. Retry request