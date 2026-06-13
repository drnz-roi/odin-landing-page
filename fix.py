html = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Landing Page</title>
    <link rel="stylesheet" href="style.css">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;900&display=swap" rel="stylesheet">
  </head>
  <body>
    <div class="header">
      <div class="logo">Header Logo</div>
      <ul class="nav">
        <li><a href="#">header link one</a></li>
        <li><a href="#">header link two</a></li>
        <li><a href="#">header link three</a></li>
      </ul>
    </div>

    <div class="hero">
      <div class="hero-text">
        <h1>This website is awesome</h1>
        <p>This website has some subtext that goes here under the main title. It is a smaller font and the color is lower contrast.</p>
        <button class="btn">Sign up</button>
      </div>
      <div class="hero-image">this is a placeholder for an image</div>
    </div>

    <div class="info">
      <h2>Some random information.</h2>
      <div class="cards">
        <div class="card">
          <div class="card-img"></div>
          <p>this is some subtext under an illustration or image</p>
        </div>
        <div class="card">
          <div class="card-img"></div>
          <p>this is some subtext under an illustration or image</p>
        </div>
        <div class="card">
          <div class="card-img"></div>
          <p>this is some subtext under an illustration or image</p>
        </div>
        <div class="card">
          <div class="card-img"></div>
          <p>this is some subtext under an illustration or image</p>
        </div>
      </div>
    </div>

    <div class="quote">
      <p>This is an inspiring quote, or a testimonial from a customer. Maybe it is just filling up space, or maybe people will actually read it. Who knows? All I know is that it looks nice.</p>
      <p class="attribution">-Thor, God of Thunder</p>
    </div>

    <div class="cta">
      <div class="cta-text">
        <p class="cta-title">Call to action! It is time!</p>
        <p class="cta-sub">Sign up for our product by clicking that button right over there!</p>
      </div>
      <button class="btn">Sign up</button>
    </div>

    <div class="footer">
      <p>Copyright 2021</p>
    </div>
  </body>
</html>"""
open("index.html", "w").write(html)
print("html saved")
