# DigiDas

[Browse the store](https://aakashpro50.github.io/digidas/) · [Contact](contact.html) · [Refund policy](refund-policy.html)

A mobile storefront for digital guides and courses with English, Hindi and Hinglish copy. Visitors can browse the catalog and initiate a WhatsApp order. The static site does not verify payment on a server.

![DigiDas storefront artwork](og-image.png)

## Run locally

From the repository root, run `python3 -m http.server 8000 --bind 127.0.0.1`. Open [localhost:8000](http://localhost:8000). The site uses HTML, CSS and JavaScript with no build step.

## Catalog maintenance

| Change | Where to look |
| --- | --- |
| Product data, page layout, language strings and order links | [index.html](index.html) |
| Full covers and smaller images | [covers](covers/) and [thumbnails](covers/thumbs/) |
| Search metadata | [sitemap.xml](sitemap.xml) and [robots.txt](robots.txt) |
| Store information | [Contact](contact.html), [refunds](refund-policy.html) and [cancellations](cancellation-policy.html) |

Before publishing, check a product in all three languages, verify its price and cover, and inspect the generated order text without sending a real order. Check mobile navigation and policy links. Keep private order data and payment records out of this public repository.

Maintained by [Akash Das](https://github.com/Aakashpro50).
