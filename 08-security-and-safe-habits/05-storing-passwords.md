# Lesson 5: Storing passwords

Never store a password. Store a **hash** of it. A hash is a scrambled version that can't be turned back. Add a random **salt**, and use a slow method so guessing is hard.

```python
import hashlib
import hmac
import os

def hash_password(password):
    salt = os.urandom(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return salt, digest

def check_password(password, salt, digest):
    attempt = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return hmac.compare_digest(attempt, digest)

salt, digest = hash_password("correct horse battery staple")
print(check_password("correct horse battery staple", salt, digest))
print(check_password("wrong guess", salt, digest))
```
In real projects, use a well-tested library for this rather than writing your own.

## Your tasks
- **Start here:** run it.
- **Build it:** print `digest.hex()` twice for the same password. Why is it different each time?
- **Challenge:** explain why a website that can email you your old password is doing something wrong.

Next: [Trusting input](06-trusting-input.md)
