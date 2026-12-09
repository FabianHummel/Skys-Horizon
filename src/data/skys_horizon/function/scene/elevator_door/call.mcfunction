playsound minecraft:block.amethyst_block.fall block @a ~ ~ ~ 1 1
data modify entity @n[tag=skys_horizon.scene.elevator.button.bulb] block_state set value {\
    id: "minecraft:waxed_exposed_copper_bulb",\
    properties: {\
        lit: "true"\
    }\
}

function cb:schedule {\
    ticks: 100,\
    selector: "@n[tag=skys_horizon.scene.elevator.button.bulb]",\
    command: "data modify entity @s block_state set value {\
        id: 'minecraft:waxed_exposed_copper_bulb',\
        properties: {\
            lit: 'false'\
        }\
    }"\
}

$execute as $(selector) if entity @s[tag=skys_horizon.scene.elevator_door.open] run return fail

$execute if predicate { type: "minecraft:random_chance", chance: 0.5 } as $(selector) run return run function skys_horizon:scene/elevator_door/open

$execute at $(selector) run playsound minecraft:entity.minecart.inside block @a ~ ~ ~ 0.5

$function cb:schedule {\
    ticks: 120,\
    selector: "$(selector)",\
    command: "function skys_horizon:scene/elevator_door/open"\
}
