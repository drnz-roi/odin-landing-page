css = """@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;900&display=swap');

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: Roboto, sans-serif;
}

/* HEADER */
.header {
  background: #1F2937;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 48px;
}

.logo {
  color: #F9FAF8;
  font-size: 24px;
  font-weight: 900;
}

.nav {
  list-style: none;
  display: flex;
  gap: 16px;
}

.nav a {
  color: #E5E7EB;
  text-decoration: none;
  font-size: 18px;
}

/* HERO */
.hero {
  background: #1F2937;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 48px;
  padding: 48px;
}

.hero-text {
  display: flex;
  flex-direction: column;
  gap: 16px;
  max-width: 500px;
}

.hero-text h1 {
  color: #F9FAF8;
  font-size: 48px;
  font-weight: 900;
}

.hero-text p {
  color: #E5E7EB;
  font-size: 18px;
}

.hero-image {
  background: #6b7280;
  color: #e5e7eb;
  width: 300px;
  height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
}

/* BUTTONS */
.btn {
  background: #3882F6;
  color: white;
  border: none;
  border-radius: 8px;
  padding: 10px 24px;
  font-size: 16px;
  font-family: Roboto, sans-serif;
  cursor: pointer;
  align-self: flex-start;
}

/* INFO */
.info {
  padding: 64px 48px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 32px;
}

.info h2 {
  font-size: 36px;
  font-weight: 900;
  color: #1F2937;
}

.cards {
  display: flex;
  gap: 32px;
}

.card {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  width: 150px;
  text-align: center;
  font-size: 14px;
}

.card-img {
  width: 120px;
  height: 120px;
  border: 3px solid #3882F6;
  border-radius: 8px;
}

/* QUOTE */
.quote {
  background: #E5E7EB;
  padding: 64px 128px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.quote p {
  font-size: 36px;
  font-weight: 300;
  font-style: italic;
  color: #1F2937;
}

.attribution {
  font-weight: 900;
  align-self: flex-end;
}

/* CTA */
.cta {
  background: #3882F6;
  margin: 64px auto;
  width: 80%;
  border-radius: 8px;
  padding: 32px 64px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.cta-title {
  color: white;
  font-size: 18px;
  font-weight: 900;
}

.cta-sub {
  color: #E5E7EB;
  font-size: 14px;
}

.cta .btn {
  border: 2px solid white;
  background: #3882F6;
  white-space: nowrap;
}

/* FOOTER */
.footer {
  background: #1F2937;
  color: #E5E7EB;
  text-align: center;
  padding: 24px;
}"""
open("style.css", "w").write(css)
print("css saved")
