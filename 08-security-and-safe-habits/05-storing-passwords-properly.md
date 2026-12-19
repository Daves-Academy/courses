# Lesson 5: Storing passwords properly

If your app has accounts, you'll hold people's passwords. If your database leaks and the passwords are readable, every user is in trouble, especially since many reuse passwords.

#### Hashing
A **hash** is a scrambled version of the password that can't be turned back into the original. To check a login, you scramble what was typed and compare it with the stored scramble.

#### Salt
A **salt** is a random extra value mixed in before hashing, one per user. Without it, two people with the same password have the same hash, and attackers can use giant tables of precomputed hashes. With salt, every hash is different.

#### Slow on purpose
Fast hashes like plain SHA-256 let attackers try billions of guesses a second. Password methods such as **scrypt**, **bcrypt** and **Argon2** are slow and memory-hungry on purpose.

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
`hmac.compare_digest` compares in a way that doesn't leak timing information.

#### What you store
Store the salt and the digest (in the database), never the password.

#### Don't write your own
This is for understanding. In real projects, use a tested library or your framework's built-in password tools, and keep it up to date.

#### Related rules
- Never email a password or show it in an error message.
- A "forgot password" feature should send a reset link, never the old password. If a site can tell you your old password, it stored it badly.
- Limit login attempts to slow down guessing.
- Offer two-factor authentication.

## Watch out
- Storing passwords as plain text, or with a fast hash like MD5.
- Using the same salt for everyone.
- Inventing your own scrambling method.
- Logging passwords by accident when debugging.

## Try these

1. (easy) Run the example and read the two results.
2. (easy) Print `digest.hex()` twice for the same password and notice they differ. Why?
3. (medium) Write a `register(username, password)` that stores the salt and digest in a dictionary.
4. (medium) Write a `login(username, password)` that checks it.
5. (medium) Make `register` refuse passwords shorter than 12 characters.
6. (hard) Explain why a website that can email you your old password is doing something wrong.
7. (hard) Add a limit: after 3 wrong tries, `login` refuses for that user.
8. (hard) Explain why hashing is not the same as encryption.

## Check yourself

1. Why use a salt?
2. Why is a slow hash good for passwords?
3. What do you store for each user?
4. Can a hash be turned back into the password?

<details><summary>Answers</summary>

1. So the same password gives a different hash for each user.
2. It makes guessing millions of passwords far more expensive.
3. The salt and the hash, not the password.
4. No, it's one-way.

</details>

---
Previous: [Keeping secrets out of code](04-keeping-secrets-out-of-code.md) | [Back to the course](README.md) | Next: [Trusting input](06-trusting-input.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
