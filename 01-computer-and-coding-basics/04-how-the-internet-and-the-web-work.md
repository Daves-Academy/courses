# Lesson 4: How the internet and the web work

#### The internet and the web
The **internet** is the worldwide network of connected computers, like the roads. The **World Wide Web** is one thing that travels on it, a collection of pages and sites, like the shops on the roads. Email, video calls and games also use the internet but aren't the web.

#### Clients and servers
A **server** is a computer that stores a website and sends it out when asked. A **client** is the computer that asks, such as your laptop. A **browser** (Chrome, Edge, Firefox, Safari) is the program that asks and then shows you the page.

#### Reading a web address
```text
https://www.example.com/lessons/intro.html?lang=en
```
| Part | Meaning |
|---|---|
| `https://` | the way to talk to the server, with `s` meaning secure |
| `www.example.com` | the **domain**, the name of the site |
| `/lessons/intro.html` | the **path**, which page on the site |
| `?lang=en` | extra information sent along |

The address bar is the best place to check where you really are. Look at the part right after `https://` and before the first `/`.

#### What happens when you open a page
1. You type an address.
2. Your computer asks the **DNS** (the internet's address book) for the number address of that name.
3. Your browser sends a request to that server.
4. The server sends back the page's files: **HTML** (the content), **CSS** (the look) and **JavaScript** (the behaviour).
5. Your browser puts them together and draws the page.

#### Secure connections
`https` scrambles the conversation, so people between you and the server can't read it. The padlock only tells you the connection is private. It doesn't mean the site is honest. Scam sites use it too.

#### Searching
A search engine finds pages for you. To search well:
- Use a few key words rather than a whole sentence.
- Put exact phrases in quotes.
- Add `-word` to leave a word out.
- Check the source of what you find. Anyone can publish anything.

#### Cookies
Sites store small files called **cookies** to remember you, such as being signed in. Some track you across sites. You can choose which to accept on the pop-up. Choose only the essential ones if you can.

## Watch out
- Treating the padlock as proof a site is trustworthy.
- Believing the first search result is the best or the truth.
- Thinking pages are "in the cloud" with no real computers. Somewhere a real server is working.
- Clicking "accept all" without reading.

## Try these

1. (easy) Write the four parts of a web address in your own words using the table.
2. (easy) Open a site and find its domain, path and whether it uses `https`.
3. (medium) Search for the same question with a long sentence and then with three key words, and compare.
4. (medium) Use quotes to search for an exact phrase.
5. (medium) Open your browser's cookie settings and find out what is stored for one site.
6. (hard) Press `F12`, open the Network tab, reload a page and list three kinds of file it fetched.
7. (hard) Explain, step by step, what happens between typing an address and seeing a page.
8. (hard) Find two sources that disagree about something, and decide which to trust and why.

## Check yourself

1. What is the difference between the internet and the web?
2. What does the padlock tell you?
3. What does DNS do?
4. What are the three kinds of files that make up a page?

<details><summary>Answers</summary>

1. The internet is the network; the web is pages and sites that travel over it.
2. The connection is private, not that the site is honest.
3. Turns a site name into its number address.
4. HTML, CSS and JavaScript.

</details>

---
Previous: [Using the keyboard and mouse well](03-using-the-keyboard-and-mouse-well.md) | [Back to the course](README.md) | Next: [Staying safe and kind online](05-staying-safe-and-kind-online.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
