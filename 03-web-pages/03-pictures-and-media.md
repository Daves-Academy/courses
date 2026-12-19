# Lesson 3: Pictures and media

#### The image tag
Put the file in the same folder as your page.

```html
<img src="cat.jpg" alt="An orange cat asleep on a sofa" width="400" height="300">
```
- `src` is the file.
- `alt` describes the picture for people who can't see it, and shows if the picture fails to load.
- `width` and `height` stop the page jumping about as the picture loads.

#### Writing good alt text
Describe what matters about the picture in its context, in a short sentence. For a decorative picture that adds nothing, use an empty `alt=""` so screen readers skip it.

#### Captions
```html
<figure>
  <img src="cat.jpg" alt="An orange cat asleep on a sofa" width="400" height="300">
  <figcaption>Miso, after lunch.</figcaption>
</figure>
```

#### File types
| Type | Best for |
|---|---|
| JPG | photos |
| PNG | pictures with sharp edges or see-through parts |
| SVG | logos and icons that stay sharp at any size |
| WebP | small files for photos and pictures |

Big pictures make pages slow. Resize photos before you add them (a phone photo can be 5 MB; a web picture rarely needs more than 200 KB).

#### Audio and video
```html
<video controls width="480" style="max-width: 100%">
  <source src="clip.mp4" type="video/mp4">
  Your browser can't play this video.
</video>
```
Always add `controls`, and avoid autoplay with sound.

#### Using pictures legally
Only use pictures you took, made, or that have a licence allowing it (such as Creative Commons). Credit the maker if the licence asks. Searching for an image online doesn't mean you can use it.

## Watch out
- Leaving out `alt`.
- Putting "image of" in alt text, since screen readers already say it's an image.
- Uploading huge, uncompressed photos.
- Using pictures you don't have the right to use.

## Try these

1. (easy) Add a picture and write its `alt` text.
2. (easy) Rename the file so the link breaks. Read what the browser shows, then fix it.
3. (medium) Put the picture in a `<figure>` with a caption.
4. (medium) Write `alt` text for three different pictures: a photo of a pet, a chart, and a decorative line.
5. (medium) Find a picture with a licence that lets you use it, and note the licence and maker.
6. (hard) Compare the file sizes of a JPG and a PNG of the same photo and note which is smaller.
7. (hard) Make a gallery of three pictures using `figure`.
8. (hard) Add a short video with `controls` and a fallback message.

## Check yourself

1. What is `alt` text for?
2. What should `alt` be for a purely decorative picture?
3. Which format is best for a logo that stays sharp when enlarged?
4. Can you use any picture you find online?

<details><summary>Answers</summary>

1. Describing a picture for people who can't see it.
2. Empty: `alt=""`
3. SVG
4. No, only ones you have the right to use.

</details>

---
Previous: [Text, lists and links](02-text-lists-and-links.md) | [Back to the course](README.md) | Next: [Page structure](04-page-structure.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
