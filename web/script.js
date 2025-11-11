const video = document.getElementById("camera");
      navigator.mediaDevices
        .getUserMedia({ video: true })
        .then((stream) => {
          video.srcObject = stream;
        })
        .catch((err) => console.error("Erreur caméra:", err));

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