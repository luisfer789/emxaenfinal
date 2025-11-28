from flask import Flask, render_template, jsonify, request, redirect, url_for, session, flash
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_super_segura_123456'  # Cámbiala por una clave distinta

# 🔐 Credenciales de administrador
ADMIN_CREDENTIALS = {
    'admin': 'admin123',
    'usuario': 'password123'
}

# 🔒 Decorador para rutas protegidas
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            flash('Debes iniciar sesión para acceder a esta página', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


# ------------------------------
# 📌 Clase Scraper
# ------------------------------
class NewsScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

    def scrape_diario_correo(self):
        try:
            url = 'https://diariocorreo.pe/'
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            news = []
            articles = soup.find_all('article', limit=15)

            for article in articles:
                title_elem = article.find(['h2', 'h3', 'a'])
                img_elem = article.find('img')
                link_elem = article.find('a', href=True)

                if title_elem:
                    title = title_elem.get_text(strip=True)
                    img_url = img_elem.get('data-src') or img_elem.get('src') if img_elem else \
                        'https://via.placeholder.com/400x250/667eea/ffffff?text=Diario+Correo'
                    link = link_elem['href'] if link_elem else '#'

                    if len(title) > 20:
                        news.append({
                            'title': title,
                            'description': 'Noticias nacionales de Perú',
                            'source': 'Diario Correo',
                            'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
                            'image': img_url,
                            'link': link if link.startswith('http') else f'https://diariocorreo.pe{link}'
                        })

            return news[:5]
        except Exception as e:
            print(f"Error scraping Diario Correo: {e}")
            return []

    def scrape_trome(self):
        try:
            url = 'https://trome.com/'
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            news = []
            articles = soup.find_all('article', limit=15)

            for article in articles:
                title_elem = article.find(['h2', 'h3'])
                img_elem = article.find('img')
                link_elem = article.find('a', href=True)

                if title_elem:
                    title = title_elem.get_text(strip=True)
                    img_url = img_elem.get('data-src') or img_elem.get('src') if img_elem else \
                        'https://via.placeholder.com/400x250/e74c3c/ffffff?text=Trome'
                    link = link_elem['href'] if link_elem else '#'

                    if len(title) > 20:
                        news.append({
                            'title': title,
                            'description': 'Noticias populares de Perú',
                            'source': 'Trome',
                            'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
                            'image': img_url,
                            'link': link if link.startswith('http') else f'https://trome.com{link}'
                        })

            return news[:5]
        except Exception as e:
            print(f"Error scraping Trome: {e}")
            return []

    def scrape_rpp(self):
        try:
            url = 'https://rpp.pe/'
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            news = []
            articles = soup.find_all(['article', 'div'], class_=['story', 'noticia', 'card'], limit=15)

            for article in articles:
                title_elem = article.find(['h2', 'h3', 'h4', 'a'])
                img_elem = article.find('img')
                link_elem = article.find('a', href=True)

                if title_elem:
                    title = title_elem.get_text(strip=True)
                    img_url = img_elem.get('data-src') or img_elem.get('src') if img_elem else \
                        'https://via.placeholder.com/400x250/e67e22/ffffff?text=RPP'
                    link = link_elem['href'] if link_elem else '#'

                    if len(title) > 20:
                        news.append({
                            'title': title,
                            'description': 'Radio Programas del Perú - Noticias',
                            'source': 'RPP',
                            'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
                            'image': img_url,
                            'link': link if link.startswith('http') else f'https://rpp.pe{link}'
                        })

            return news[:5]
        except Exception as e:
            print(f"Error scraping RPP: {e}")
            return []

    def scrape_bbc(self):
        try:
            url = 'https://www.bbc.com/news'
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            news = []
            articles = soup.find_all('div', {'data-testid': 'card-text-wrapper'}, limit=10)

            for article in articles:
                title_elem = article.find('h2')
                desc_elem = article.find('p')

                if title_elem:
                    news.append({
                        'title': title_elem.get_text(strip=True),
                        'description': desc_elem.get_text(strip=True) if desc_elem else 'Noticias internacionales',
                        'source': 'BBC News',
                        'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
                        'image': 'https://via.placeholder.com/400x250/bb1919/ffffff?text=BBC+News',
                        'link': 'https://www.bbc.com/news'
                    })

            return news[:5]
        except Exception as e:
            print(f"Error scraping BBC: {e}")
            return []

    def scrape_reuters(self):
        try:
            url = 'https://www.reuters.com/world/'
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            news = []
            articles = soup.find_all('a', {'data-testid': 'Heading'}, limit=10)

            for article in articles:
                title = article.get_text(strip=True)
                if title and len(title) > 20:
                    news.append({
                        'title': title,
                        'description': 'Noticia internacional de Reuters',
                        'source': 'Reuters',
                        'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
                        'image': 'https://via.placeholder.com/400x250/ff6200/ffffff?text=Reuters',
                        'link': 'https://www.reuters.com/world/'
                    })

            return news[:5]
        except Exception as e:
            print(f"Error scraping Reuters: {e}")
            return []

    def scrape_techcrunch(self):
        try:
            url = 'https://techcrunch.com/'
            response = requests.get(url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            news = []
            articles = soup.find_all('h2', class_='wp-block-post-title', limit=10)

            for article in articles:
                title = article.get_text(strip=True)
                if title:
                    news.append({
                        'title': title,
                        'description': 'Noticia de tecnología y startups',
                        'source': 'TechCrunch',
                        'date': datetime.now().strftime('%Y-%m-%d %H:%M'),
                        'image': 'https://via.placeholder.com/400x250/0a0/ffffff?text=TechCrunch',
                        'link': 'https://techcrunch.com/'
                    })

            return news[:5]
        except Exception as e:
            print(f"Error scraping TechCrunch: {e}")
            return []

    def get_all_news(self):
        all_news = []
        all_news.extend(self.scrape_diario_correo())
        all_news.extend(self.scrape_trome())
        all_news.extend(self.scrape_rpp())
        all_news.extend(self.scrape_bbc())
        all_news.extend(self.scrape_reuters())
        all_news.extend(self.scrape_techcrunch())
        return all_news


scraper = NewsScraper()

# ------------------------------
# 🔐 Rutas de autenticación
# ------------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username in ADMIN_CREDENTIALS and ADMIN_CREDENTIALS[username] == password:
            session['logged_in'] = True
            session['username'] = username
            flash(f'¡Bienvenido {username}!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Usuario o contraseña incorrectos', 'error')

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('Has cerrado sesión exitosamente', 'info')
    return redirect(url_for('index'))


# ------------------------------
# 🔧 Panel Admin
# ------------------------------
@app.route('/admin')
@login_required
def admin_dashboard():
    return render_template('admin.html', username=session.get('username'))


# ------------------------------
# 🌐 Rutas públicas
# ------------------------------
@app.route('/')
def index():
    noticias = scraper.get_all_news()
    return render_template(
        'index.html',
        noticias=noticias,
        logged_in=session.get('logged_in', False)
    )

@app.route('/configuracion')
def configuracion():
    return render_template('configuracion.html')


@app.route('/api/news')
def get_news():
    return jsonify(scraper.get_all_news())


@app.route('/api/news/<source>')
def get_news_by_source(source):
    source_map = {
        'diariocorreo': scraper.scrape_diario_correo,
        'trome': scraper.scrape_trome,
        'rpp': scraper.scrape_rpp,
        'bbc': scraper.scrape_bbc,
        'reuters': scraper.scrape_reuters,
        'techcrunch': scraper.scrape_techcrunch
    }

    scraper_func = source_map.get(source.lower())
    return jsonify(scraper_func() if scraper_func else [])




# ------------------------------
# 🚀 Iniciar servidor
# ------------------------------
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
