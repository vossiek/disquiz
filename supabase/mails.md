# E-Mail-Vorlagen für Supabase Auth

Einzutragen im Supabase-Dashboard unter **Authentication → Emails → Templates**.
DisQuiz verschickt zwei Arten von Mails:

- **Confirm signup**: beim allerersten Anmelden mit einer Adresse
- **Magic Link**: bei jedem weiteren Anmelden

`{{ .ConfirmationURL }}` muss genau so stehen bleiben, Supabase setzt dort den Link ein.

Absender: **DisQuiz <disquiz@vossiek.io>** über Brevo-SMTP (Domain vossiek.io bei Brevo authentifiziert,
DKIM `brevo1/brevo2._domainkey`, SPF mit `include:spf.brevo.com`).

Einzutragen unter **Authentication → Emails → SMTP Settings**:

| Feld | Wert |
|---|---|
| Sender email | `disquiz@vossiek.io` |
| Sender name | `DisQuiz` |
| Host | `smtp-relay.brevo.com` |
| Port | `587` |
| Username | SMTP-Login aus Brevo (SMTP & API → SMTP) |
| Password | SMTP-Schlüssel aus Brevo (nicht der API-Schlüssel, nie ins Repo) |

---

## Confirm signup

**Subject**

```
Dein Link für DisQuiz
```

**Body (HTML)**

```html
<div style="font-family:Arial,Helvetica,sans-serif;max-width:520px;margin:0 auto;color:#17171a">
  <div style="background:#ffd60a;padding:18px 22px;border-radius:6px 6px 0 0">
    <div style="font-size:26px;font-weight:800">DisQuiz</div>
    <div style="font-size:14px">das Handelsmarken-Quiz</div>
  </div>
  <div style="padding:22px;border:2px solid #ffd60a;border-top:0;border-radius:0 0 6px 6px">
    <p style="font-size:17px;margin:0 0 14px"><b>Fast geschafft!</b></p>
    <p style="margin:0 0 18px">Klick auf den Knopf, um deine E-Mail-Adresse zu bestätigen. Danach spielt ihr DisQuiz mit bis zu 8 Spielern, mit Nenne 3 und K.-o.-Modus.</p>
    <p style="margin:0 0 22px"><a href="{{ .ConfirmationURL }}" style="display:inline-block;background:#d62828;color:#fff;font-weight:700;font-size:17px;text-decoration:none;padding:12px 22px;border-radius:4px">Jetzt anmelden</a></p>
    <p style="font-size:13px;color:#5d5d63;margin:0 0 6px">Öffne den Link am besten auf dem Gerät, auf dem du spielen willst. Er gilt nur einmal und läuft nach einer Stunde ab.</p>
    <p style="font-size:13px;color:#5d5d63;margin:0">Du hast dich nicht bei DisQuiz angemeldet? Dann ignoriere diese Mail einfach, es passiert nichts.</p>
  </div>
  <p style="font-size:12px;color:#5d5d63;text-align:center;margin:14px 0 0">DisQuiz · <a href="https://disquiz.vossiek.io/impressum/" style="color:#5d5d63">Impressum</a> · <a href="https://disquiz.vossiek.io/datenschutz/" style="color:#5d5d63">Datenschutz</a></p>
</div>
```

---

## Magic Link

**Subject**

```
Dein Anmeldelink für DisQuiz
```

**Body (HTML)**

```html
<div style="font-family:Arial,Helvetica,sans-serif;max-width:520px;margin:0 auto;color:#17171a">
  <div style="background:#ffd60a;padding:18px 22px;border-radius:6px 6px 0 0">
    <div style="font-size:26px;font-weight:800">DisQuiz</div>
    <div style="font-size:14px">das Handelsmarken-Quiz</div>
  </div>
  <div style="padding:22px;border:2px solid #ffd60a;border-top:0;border-radius:0 0 6px 6px">
    <p style="font-size:17px;margin:0 0 14px"><b>Willkommen zurück!</b></p>
    <p style="margin:0 0 18px">Klick auf den Knopf, dann bist du angemeldet und es geht direkt weiter.</p>
    <p style="margin:0 0 22px"><a href="{{ .ConfirmationURL }}" style="display:inline-block;background:#d62828;color:#fff;font-weight:700;font-size:17px;text-decoration:none;padding:12px 22px;border-radius:4px">Anmelden und spielen</a></p>
    <p style="font-size:13px;color:#5d5d63;margin:0 0 6px">Öffne den Link am besten auf dem Gerät, auf dem du spielen willst. Er gilt nur einmal und läuft nach einer Stunde ab.</p>
    <p style="font-size:13px;color:#5d5d63;margin:0">Du wolltest dich gar nicht anmelden? Dann ignoriere diese Mail einfach, es passiert nichts.</p>
  </div>
  <p style="font-size:12px;color:#5d5d63;text-align:center;margin:14px 0 0">DisQuiz · <a href="https://disquiz.vossiek.io/impressum/" style="color:#5d5d63">Impressum</a> · <a href="https://disquiz.vossiek.io/datenschutz/" style="color:#5d5d63">Datenschutz</a></p>
</div>
```
