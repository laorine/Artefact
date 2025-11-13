const keys={};
document.addEventListener("keydown", event => {
    keys[event.key]=true;
    changeretat();
})
document.addEventListener("keyup", event => {
    keys[event.key]=false;
    changeretat();
})
function changeretat(){
            if (keys["ArrowUp"] && keys["ArrowRight"]) {
          sendCommand("Avancer + Droite");
        } else if (keys["ArrowUp"] && keys["ArrowLeft"]) {
          sendCommand("Avancer + Gauche");
        } else if (keys["ArrowDown"] && keys["ArrowRight"]) {
          sendCommand("Reculer + Droite");
        } else if (keys["ArrowDown"] && keys["ArrowLeft"]) {
          sendCommand("Reculer + Gauche");
        } else if (keys["ArrowUp"]) {
          sendCommand("Avancer");
        } else if (keys["ArrowDown"]) {
          sendCommand("Reculer");
        } else if (keys["ArrowLeft"]) {
          sendCommand("Gauche");
        } else if (keys["ArrowRight"]) {
          sendCommand("Droite");
        } else {
          sendCommand("Stop");
        }
}