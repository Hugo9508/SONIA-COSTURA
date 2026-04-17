with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update LinkedIn link
html = html.replace('navarro-comex', 'navarro-swellio')

# 2. Update Newsletter form to WhatsApp
old_newsletter = '''<input
                class="footer-form-input w-input"
                maxlength="256"
                name="Footer-Email-Two"
                data-name="Footer Email Two"
                aria-label="Seu melhor e-mail"
                placeholder="Seu melhor e-mail"
                type="email"
                id="Footer-Email-Two"
                required=""
              />'''

new_whatsapp_newsletter = '''<input
                class="footer-form-input w-input"
                maxlength="256"
                name="Footer-WhatsApp-Two"
                data-name="Footer WhatsApp Two"
                aria-label="Seu WhatsApp"
                placeholder="Seu WhatsApp"
                type="tel"
                id="Footer-WhatsApp-Two"
                required=""
              />'''

html = html.replace(old_newsletter, new_whatsapp_newsletter)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated LinkedIn link and newsletter WhatsApp.")
