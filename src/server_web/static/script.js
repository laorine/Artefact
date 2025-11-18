function sendCommand(direction) {
  fetch('/move', {
    method: 'POST',
    headers: {'Content-Type': 'application/x-www-form-urlencoded'},
    body: 'direction=' + direction
  })
  .then(response => response.text())
  .then(data => {
    document.getElementById('status').textContent = data;
  })
  .catch(err => {
    document.getElementById('status').textContent = 'Erreur d’envoi';
  });
}

function switch_user() {
  fetch('/switch', {
    method: 'POST',
    headers: {'Content-Type': 'application/x-www-form-urlencoded'},
    body: ''
  })
  .then(response => response.text())
  .then(data => {
    document.getElementById('status').textContent = data;
  })
  .catch(err => {
    document.getElementById('status').textContent = 'Erreur d’envoi';
  });
}


function updatePosition() {
  fetch('/position')
    .then(response => response.json())
    .then(data => {
      /* document.getElementById('posx').textContent = data.x;
      document.getElementById('posy').textContent = data.y;

      // data.x, data.y doivent être des coordonnées polaires ou cartésiennes adaptées
      
      // Supposons data.angle (en degrés 0-360) et data.radius (0-90) dans le cercle
      
      let angleRad = (data.angle - 90) * Math.PI / 180;  // Décalage d'angle pour l'orientation SVG
      let centerX = 100;
      let centerY = 100;
      let radius = data.radius;  // doit être entre 0 (centre) et 90 (bord)
      
      // Calcul des coordonnées cartésiennes du marqueur
      let x = centerX + radius * Math.cos(angleRad);
      let y = centerY + radius * Math.sin(angleRad);
      
      let robotPos = document.getElementById('robotPos');
      robotPos.setAttribute('cx', data.x);
      robotPos.setAttribute('cy', data.y); */
      let color = 'red';
      if (data.user) { color = 'green';} else { color = 'red';}

      document.getElementById('switch_button').style.backgroundColor = color;
    });
}


// Rafraîchit toutes les 200 ms
setInterval(updatePosition, 200);

