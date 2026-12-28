"""What the figures of the night train have in common: dark blue paint, brass, plush and steam. Nothing here is red."""
from mountain import *

TRAIN = HUSH | {
    'livery': (R('0c1438', '1c2c64', '30509c', '5c84c8', 'a4c4ec'), .7, .05),
    'plushb': (R('142c4c', '24507c', '4080a8', '78b4cc', 'b8e0e8'), .05, .05),
    'liner':  (R('3c2c5c', '644c8c', '9478b8', 'c0a8dc', 'e8d8f4'), .1, .05),
    'satin':  (R('342454', '5c4488', '9070c0', 'c8a8e8', 'f8e8ff'), 1.1, .05),
    'steamy': (R('7c88b4', 'a8b4d8', 'd0dcf0', 'f0f6ff', 'ffffff'), .05, .12),
    'copper': (R('54281c', '94502c', 'd08848', 'f4c080', 'fff0c0'), 1.2, .05),
    'silver': (R('343c5c', '606c94', '98a8c4', 'd0dcec', 'ffffff'), 1.2, .05),
    'batfur': (R('2c2034', '503c54', '806478', 'b09098', 'd8c0b8'), .0, .05),
    'wing':   (R('241c34', '443450', '6c5470', '987c90'), .15, .05),
    'glowy':  (R('e09840', 'fcd068', 'fff0a8', 'ffffff'), .1, .3),
    'doorw':  (R('3c2428', '6c4038', 'a46c4c', 'd49c68', 'f4cc94'), .25, .05),
}
