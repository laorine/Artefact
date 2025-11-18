const video = document.getElementById("camera");

// Remplace <IP_RPI> par l'adresse IP de ton Raspberry Pi
video.src = "http://<IP_RPI>:8080/?action=stream";
video.autoplay = true;
video.muted = true; 
video.play();
      const buttons = {
        up: document.getElementById("up"),
        down: document.getElementById("down"),
        left: document.getElementById("left"),
        right: document.getElementById("right"),
        stop: document.getElementById("stop"),
      };

      function sendCommand(command) {
        const msg = document.getElementById("message");
        msg.textContent = command;
      }

      function senddirection(command){
        fetch('/move',{
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: 'direction='+command
        })
        .catch(err => console.error('Erreur envoi direction:', err))
      }

            function sendetat(command){
        fetch('/etat',{
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: 'etat='+command
        })
        .catch(err => console.error('Erreur envoi etat:', err))
      }

      buttons.up.addEventListener("click", () => sendCommand("Avant"));
      buttons.down.addEventListener("click", () => sendCommand("Arrière"));
      buttons.left.addEventListener("click", () => sendCommand("Gauche"));
      buttons.right.addEventListener("click", () => sendCommand("Droite"));
      buttons.stop.addEventListener("click", () => sendCommand("Stop"));

      const keys = {};
      document.addEventListener("keydown", (event) => {
        keys[event.key] = true;
        changeretat();
      });
      document.addEventListener("keyup", (event) => {
        keys[event.key] = false;
        changeretat();
      });
      function changeretat() {
        if (keys["ArrowUp"] && keys["ArrowRight"]) {
          sendCommand("Avancer + Droite");
          senddirection("Avancer_Droite");
        } else if (keys["ArrowUp"] && keys["ArrowLeft"]) {
          sendCommand("Avancer + Gauche");
          senddirection("Avancer_Gauche");
        } else if (keys["ArrowDown"] && keys["ArrowRight"]) {
          sendCommand("Reculer + Droite");
          senddirection("Reculer_Droite");
        } else if (keys["ArrowDown"] && keys["ArrowLeft"]) {
          sendCommand("Reculer + Gauche");
          senddirection("Reculer_Gauche");
        } else if (keys["ArrowUp"]) {
          sendCommand("Avancer");
          senddirection("Avancer");
        } else if (keys["ArrowDown"]) {
          sendCommand("Reculer");
          senddirection("Reculer");
        } else if (keys["ArrowLeft"]) {
          sendCommand("Gauche");
          senddirection("Gauche");
        } else if (keys["ArrowRight"]) {
          sendCommand("Droite");
          senddirection("Droite");
        } else {
          sendCommand("Stop");
          senddirection("Stop");
        }
      }
      const btn = document.getElementById('toggleBtn');
let isOn = false; 

btn.addEventListener('click', () => {
  isOn = !isOn; 

  if (isOn) {
    btn.textContent = "ON";
    btn.style.backgroundColor = "green";
  } else {
    btn.textContent = "OFF";
    btn.style.backgroundColor = "red";
  }
  onToggle(isOn);
});
function updateButtonColors() {
  const msg = document.getElementById("message").textContent;


  for (const key in buttons) {
    buttons[key].classList.remove("active");
  }

  if (msg.includes("Avant") || msg.includes("Avancer")) {
    buttons.up.classList.add("active");
  }
  if (msg.includes("Arrière") || msg.includes("Reculer")) {
    buttons.down.classList.add("active");
  }
  if (msg.includes("Gauche")) {
    buttons.left.classList.add("active");
  }
  if (msg.includes("Droite")) {
    buttons.right.classList.add("active");
  }
  if (msg.includes("Stop")) {
    buttons.stop.classList.add("active");
  }
}

const originalSendCommand = sendCommand;
sendCommand = function(command) {
  originalSendCommand(command);  
  updateButtonColors();         
}

function onToggle(state) {
  if(state){
    sendetat("Power_ON");
  } else {
    sendetat("Power_OFF");
  }
}


