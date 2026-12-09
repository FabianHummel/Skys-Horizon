function skys_horizon:scene/elevator_door/animations/open/play

function cb:schedule {\
    ticks: 200,\
    selector: "@s",\
    command: "execute if entity @s[tag=!skys_horizon.scene.elevator_door.closed] run function skys_horizon:scene/elevator_door/animations/close/play"\
}
