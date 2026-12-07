scoreboard objectives add skys_horizon.crosshair dummy
scoreboard objectives add skys_horizon.crosshair.task dummy
scoreboard objectives add skys_horizon.crosshair.task_direction dummy
scoreboard objectives add skys_horizon.crosshair.prev_task_direction dummy

execute as @a run function skys_horizon:crosshair/crosshairs/default
