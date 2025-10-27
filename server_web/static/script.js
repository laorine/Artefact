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


function updatePosition() {
  fetch('/position')
    .then(response => response.json())
    .then(data => {
      document.getElementById('posx').textContent = data.x;
      document.getElementById('posy').textContent = data.y;
    });
}

// Rafraîchit toutes les 200 ms
setInterval(updatePosition, 200);

