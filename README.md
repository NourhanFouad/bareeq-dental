# Bareeq Dental — clinic website

A one-page marketing site for a dental clinic in Nasr City, Cairo. Arabic (RTL) is
the primary version at `/`; an English version sits at `/en/` for Gulf readers.

Built as a static site: plain HTML, CSS and a small script. No build step, no
framework, no backend. Open `index.html` or visit the live link.

## What is on it

- Sticky header with phone, opening hours and a language switch.
- Hero with the clinic's promise, a live-looking "next available slots" card
  (day and time are selectable and feed the booking form), and three trust figures.
- Eight services, each with duration, starting price and what actually happens.
- Three "why us" points, three doctors with specialities and years of practice.
- Three patient reviews, a published price list of ten treatments, opening hours
  with today's row highlighted, address and a map link.
- Five-question FAQ, and a booking form that composes a WhatsApp message from the
  name, phone, visit type, day, time and notes.
- Dentist schema.org markup, `hreflang` between the two languages, `prefers-reduced-motion`
  respected, scroll-reveal only where it does not hide content from no-JS readers.

## Photographs

The photographs are stock, downloaded from Pexels and served from `assets/img/` in
this repository, so nothing depends on someone else's server. They are covered by
the Pexels licence, which allows commercial use without attribution. Pexels photo
IDs: 8413334, 5619462, 6528781, 7800666, 26244207.

They are placeholders for the client's own photography. On a real job every image
is replaced with photographs of that clinic's/restaurant's own rooms and dishes,
taken on site.

## What is not real

This is a demonstration site, not a live clinic. The clinic name, the three doctors,
the reviews, the phone number (0100 000 0000) and the address are placeholders. The
prices are realistic Cairo 2026 figures but they are illustrative. The booking form
opens WhatsApp with a prepared message; nothing is sent to a server and there is no
appointment system behind it.

## Run it

Any static server, for example:

    python3 -m http.server 8080

Then open http://localhost:8080/ (Arabic) or http://localhost:8080/en/.

## Files

    index.html            Arabic page (primary)
    en/index.html         English page
    assets/css/style.css  all styling, mobile-first
    assets/js/main.js     menu, slot picker, form to WhatsApp, scroll reveal
