let lanes = {
    "north": 5,
    "south": 3,
    "east": 4,
    "west": 2
};

let cycle = 0;
let maxCycles = 15;
let lastGreen = { "north":0, "south":0, "east":0, "west":0 };
let FAIR_WAIT = 3;

function startSimulation() {
    if(cycle >= maxCycles) return;
    cycle++;
    document.getElementById("cycle-count").innerText = cycle;

    // Random incoming cars
    for(let lane in lanes) {
        lanes[lane] += Math.floor(Math.random() * 6) + 1; // 1-6 cars
    }

    // Select lane for green (A* logic + fairness)
    let maxLane = Object.keys(lanes).reduce((a,b)=> lanes[a] > lanes[b] ? a : b);
    for(let lane in lanes){
        if(cycle - lastGreen[lane] > FAIR_WAIT){
            maxLane = lane;
            break;
        }
    }
    lastGreen[maxLane] = cycle;

    // Clear cars from selected lane (40%)
    let cleared = Math.floor(lanes[maxLane]*0.4);
    lanes[maxLane] -= cleared;

    // Update traffic lights
    for(let lane in lanes){
        let light = document.getElementById(lane + "-light");
        light.style.background = (lane===maxLane) ? "green" : "red";
    }

    // Update cars
    updateCars();

    console.log(`Cycle ${cycle} | Green: ${maxLane} | Cleared: ${cleared}`);
    
    // Next cycle
    setTimeout(startSimulation, 1000);
}

function updateCars() {
    // Remove old cars
    let oldCars = document.querySelectorAll(".car");
    oldCars.forEach(c => c.remove());

    // Add new car divs
    for(let lane in lanes){
        let laneDiv = document.getElementById(lane + "-lane");
        for(let i=0; i<Math.min(lanes[lane],20); i++){
            let car = document.createElement("div");
            car.className = "car";
            if(lane==="north") car.style.top = (300 - i*25) + "px";
            if(lane==="south") car.style.top = (i*25) + "px";
            if(lane==="east") car.style.left = (i*25) + "px";
            if(lane==="west") car.style.left = (300 - i*25) + "px";
            laneDiv.appendChild(car);
        }
    }
}
