# SAHRAVIA: Algerian desert experiences

Django 6.1 website for SAHRAVIA. Multi-page, in English, French and Spanish, with an enquiry form that emails the owner. No database models: the content lives in `website/content.py`.

## Layout

| Path | What it holds |
|---|---|
| `config/` | settings, root URLs, WSGI |
| `website/content.py` | journeys, ways, stays, FAQ, included items |
| `website/views.py`, `urls.py` | one view per page |
| `website/forms.py` | the enquiry form and its rules: 9 days only for Sefar, ways per journey, no links in notes |
| `website/services.py` | email sending in a background thread, rate limit, optional Turnstile |
| `templates/base.html` | header, footer, language links, SEO tags |
| `templates/pages/` | one template per page |
| `templates/includes/` | shared pieces: journey card, FAQ, enquiry band, icons |
| `static/` | CSS, JS, images |
| `locale/` | French and Spanish translations |
| `passenger_wsgi.py` | entry point for cPanel |

## Pages

`/en/`, `/fr/` and `/es/` prefix every page. `/` sends visitors to their browser language.

- `/` home
- `/journeys/` and `/journeys/<tadrart-rouge|tikoubaouine|sefar>/`
- `/ways-and-stays/`, `/algiers/`, `/our-story/`, `/travel-guide/`
- `/enquire/` and `/enquire/sent/`. Links can pre-fill the form: `/enquire/?journey=sefar&duration=9&algiers=1`
- `/legal/`: legal notice, privacy, photo credits
- `/sitemap.xml`, `/robots.txt`

## Run locally

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
printf 'DEBUG=True\nSECRET_KEY=dev\n' > .env
.venv/bin/python manage.py compilemessages --ignore=.venv
.venv/bin/python manage.py runserver
```

With `DEBUG=True`, enquiry emails print in the terminal instead of being sent.

Run the tests with `.venv/bin/python manage.py test website`.

## Deploy on cPanel

Django 6.1 needs Python 3.12 or newer. Check that "Setup Python App" offers it.

1. Upload the project without `.venv`, `.env` and `logs/`.
2. In **Setup Python App**, create an app: Python 3.12 or newer, application root set to the project folder, application URL set to your domain, startup file `passenger_wsgi.py`, entry point `application`.
3. Create a mailbox in **Email Accounts**, for example `contact@sahravia.com`.
4. Copy `.env.example` to `.env` in the project folder and fill it in. Generate `SECRET_KEY` with `python -c "import secrets; print(secrets.token_urlsafe(50))"`.
5. In the app's terminal, activate the virtualenv that cPanel shows, then run:
   ```bash
   pip install -r requirements.txt
   python manage.py compilemessages
   python manage.py collectstatic --noinput
   python manage.py check --deploy
   ```
6. Restart the app in **Setup Python App**.
7. Send a test enquiry. If no email arrives, read `logs/site.log`. A failed send is logged there with the full enquiry, so the lead is not lost.

## Editing content

- Text on a page: edit the template in `templates/pages/`.
- Journeys, ways, stays, FAQ: edit `website/content.py`.
- After changing any English text, update the translations:
  ```bash
  python manage.py makemessages -l fr -l es --no-location --ignore=.venv --ignore=staticfiles
  # add the new strings to locale/translations.py, then:
  python locale/fill_po.py
  python manage.py compilemessages --ignore=.venv
  ```
  `fill_po.py` lists any string that has no translation yet.

## Spam protection

The enquiry form has several layers, so a bot that passes one still fails another:

- a hidden honeypot field that people never see;
- a signed timestamp, so forms sent in under 4 seconds or with a forged timestamp are dropped;
- at most 5 enquiries per IP address per hour;
- no links allowed in the notes;
- optional Cloudflare Turnstile. Set `TURNSTILE_SITE_KEY` and `TURNSTILE_SECRET_KEY` in `.env` to turn it on.

Dropped spam still sees the "thank you" page, so bots learn nothing. Emails go only to `CONTACT_EMAIL`, with Reply-To set to the visitor, so nobody can use the form to send mail to other people.

## Photos

Photos come from Wikimedia Commons under the licences listed on `/legal/`. To use your own, replace the files in `static/images/` and keep the same names.
