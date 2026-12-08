# Auto-adapted from S.T.A.L.K.E.R. Shading v3.7 (by theysani)
# Updated for Blender 4.0 / 5.x compatibility and node-group reuse.

# blender modules
import bpy

# addon modules
from . import compat


GROUP_NAME = 'Base Shading'


def get_advanced_shading_group():
    existing = bpy.data.node_groups.get(GROUP_NAME)
    if existing is not None:
        return existing

    #initialize NodeGroup.455 node group
    def nodegroup_455_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.455")
        if existing is not None:
            return existing
        nodegroup_455 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.455")

        #initialize nodegroup_455 nodes
        #node Frame.002
        frame_002 = nodegroup_455.nodes.new("NodeFrame")
        frame_002.name = "Frame.002"
        frame_002.label_size = 20
        frame_002.shrink = True

        #node Group Input
        group_input = nodegroup_455.nodes.new("NodeGroupInput")
        group_input.name = "Group Input"
        #nodegroup_455 inputs
        #input _bump texture
        compat.new_group_socket(nodegroup_455, 'INPUT', 'NodeSocketColor', "_bump texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input alpha from _bump
        compat.new_group_socket(nodegroup_455, 'INPUT', 'NodeSocketFloatFactor', "alpha from _bump", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input _bump# texture
        compat.new_group_socket(nodegroup_455, 'INPUT', 'NodeSocketColor', "_bump# texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Convert Y normal
        compat.new_group_socket(nodegroup_455, 'INPUT', 'NodeSocketFloatFactor', "Convert Y normal", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')



        #node Combine Color
        combine_color = nodegroup_455.nodes.new("ShaderNodeCombineColor")
        combine_color.name = "Combine Color"
        combine_color.mode = 'RGB'

        #node Separate Color.002
        separate_color_002 = nodegroup_455.nodes.new("ShaderNodeSeparateColor")
        separate_color_002.name = "Separate Color.002"
        separate_color_002.mode = 'RGB'

        #node Separate Color.001
        separate_color_001 = nodegroup_455.nodes.new("ShaderNodeSeparateColor")
        separate_color_001.name = "Separate Color.001"
        separate_color_001.mode = 'RGB'

        #node Math.005
        math_005 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_005.name = "Math.005"
        math_005.operation = 'ADD'
        math_005.use_clamp = False
        #Value_002
        math_005.inputs[2].default_value = 0.5

        #node Math.006
        math_006 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_006.name = "Math.006"
        math_006.operation = 'ADD'
        math_006.use_clamp = False
        #Value_002
        math_006.inputs[2].default_value = 0.5

        #node Math.007
        math_007 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_007.name = "Math.007"
        math_007.operation = 'ADD'
        math_007.use_clamp = False
        #Value_002
        math_007.inputs[2].default_value = 0.5

        #node Math.015
        math_015 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_015.name = "Math.015"
        math_015.operation = 'MULTIPLY'
        math_015.use_clamp = False
        #Value_002
        math_015.inputs[2].default_value = 0.5

        #node Math.016
        math_016 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_016.name = "Math.016"
        math_016.operation = 'ADD'
        math_016.use_clamp = False
        #Value_002
        math_016.inputs[2].default_value = 0.5

        #node Math.017
        math_017 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_017.name = "Math.017"
        math_017.operation = 'ADD'
        math_017.use_clamp = False
        #Value_002
        math_017.inputs[2].default_value = 0.5

        #node Math.012
        math_012 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_012.name = "Math.012"
        math_012.operation = 'DIVIDE'
        math_012.use_clamp = False
        #Value_002
        math_012.inputs[2].default_value = 0.5

        #node Math.020
        math_020 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_020.name = "Math.020"
        math_020.operation = 'MULTIPLY'
        math_020.use_clamp = False
        #Value_002
        math_020.inputs[2].default_value = 0.5

        #node Math.019
        math_019 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_019.name = "Math.019"
        math_019.operation = 'MULTIPLY'
        math_019.use_clamp = False
        #Value_002
        math_019.inputs[2].default_value = 0.5

        #node Math.008
        math_008 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_008.name = "Math.008"
        math_008.operation = 'MULTIPLY'
        math_008.use_clamp = False
        #Value_001
        math_008.inputs[1].default_value = 0.5
        #Value_002
        math_008.inputs[2].default_value = 0.5

        #node Math.002
        math_002 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_002.name = "Math.002"
        math_002.operation = 'MULTIPLY'
        math_002.use_clamp = False
        #Value_001
        math_002.inputs[1].default_value = 0.5
        #Value_002
        math_002.inputs[2].default_value = 0.5

        #node Math.003
        math_003 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_003.name = "Math.003"
        math_003.operation = 'MULTIPLY'
        math_003.use_clamp = False
        #Value_001
        math_003.inputs[1].default_value = 0.5
        #Value_002
        math_003.inputs[2].default_value = 0.5

        #node Math.010
        math_010 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_010.name = "Math.010"
        math_010.operation = 'ADD'
        math_010.use_clamp = False
        #Value_001
        math_010.inputs[1].default_value = 0.5
        #Value_002
        math_010.inputs[2].default_value = 0.5

        #node Math.011
        math_011 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_011.name = "Math.011"
        math_011.operation = 'ADD'
        math_011.use_clamp = False
        #Value_001
        math_011.inputs[1].default_value = 0.5
        #Value_002
        math_011.inputs[2].default_value = 0.5

        #node Math.009
        math_009 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_009.name = "Math.009"
        math_009.operation = 'ADD'
        math_009.use_clamp = False
        #Value_001
        math_009.inputs[1].default_value = 0.5
        #Value_002
        math_009.inputs[2].default_value = 0.5

        #node Value
        value = nodegroup_455.nodes.new("ShaderNodeValue")
        value.name = "Value"

        value.outputs[0].default_value = 1.0
        #node Math.013
        math_013 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_013.name = "Math.013"
        math_013.operation = 'MULTIPLY'
        math_013.use_clamp = False
        #Value_002
        math_013.inputs[2].default_value = 0.5

        #node Math.004
        math_004 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_004.name = "Math.004"
        math_004.operation = 'SUBTRACT'
        math_004.use_clamp = False
        #Value_001
        math_004.inputs[1].default_value = 1.0
        #Value_002
        math_004.inputs[2].default_value = 0.5

        #node Math.014
        math_014 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_014.name = "Math.014"
        math_014.operation = 'SUBTRACT'
        math_014.use_clamp = False
        #Value_001
        math_014.inputs[1].default_value = 1.0
        #Value_002
        math_014.inputs[2].default_value = 0.5

        #node Math.018
        math_018 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_018.name = "Math.018"
        math_018.operation = 'SUBTRACT'
        math_018.use_clamp = False
        #Value_001
        math_018.inputs[1].default_value = 1.0
        #Value_002
        math_018.inputs[2].default_value = 0.5

        #node Math.021
        math_021 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_021.name = "Math.021"
        math_021.operation = 'MULTIPLY'
        math_021.use_clamp = False
        #Value_002
        math_021.inputs[2].default_value = 0.5

        #node Clamp.001
        clamp_001 = nodegroup_455.nodes.new("ShaderNodeClamp")
        clamp_001.name = "Clamp.001"
        clamp_001.clamp_type = 'MINMAX'
        #Min
        clamp_001.inputs[1].default_value = 0.0
        #Max
        clamp_001.inputs[2].default_value = 1.0

        #node Clamp.003
        clamp_003 = nodegroup_455.nodes.new("ShaderNodeClamp")
        clamp_003.name = "Clamp.003"
        clamp_003.clamp_type = 'MINMAX'
        #Min
        clamp_003.inputs[1].default_value = 0.0
        #Max
        clamp_003.inputs[2].default_value = 1.0

        #node Math.022
        math_022 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_022.name = "Math.022"
        math_022.operation = 'SQRT'
        math_022.use_clamp = False
        #Value_001
        math_022.inputs[1].default_value = 0.5
        #Value_002
        math_022.inputs[2].default_value = 0.5

        #node Math.023
        math_023 = nodegroup_455.nodes.new("ShaderNodeMath")
        math_023.name = "Math.023"
        math_023.operation = 'MULTIPLY'
        math_023.use_clamp = False
        #Value_002
        math_023.inputs[2].default_value = 0.5

        #node Separate Color.003
        separate_color_003 = nodegroup_455.nodes.new("ShaderNodeSeparateColor")
        separate_color_003.name = "Separate Color.003"
        separate_color_003.mode = 'RGB'

        #node Combine Color.001
        combine_color_001 = nodegroup_455.nodes.new("ShaderNodeCombineColor")
        combine_color_001.name = "Combine Color.001"
        combine_color_001.mode = 'RGB'

        #node Invert.002
        invert_002 = nodegroup_455.nodes.new("ShaderNodeInvert")
        invert_002.name = "Invert.002"

        #node Reroute
        reroute = nodegroup_455.nodes.new("NodeReroute")
        reroute.name = "Reroute"
        #node Reroute.001
        reroute_001 = nodegroup_455.nodes.new("NodeReroute")
        reroute_001.name = "Reroute.001"
        #node Clamp.002
        clamp_002 = nodegroup_455.nodes.new("ShaderNodeClamp")
        clamp_002.name = "Clamp.002"
        clamp_002.clamp_type = 'MINMAX'
        #Min
        clamp_002.inputs[1].default_value = 0.0
        #Max
        clamp_002.inputs[2].default_value = 1.0

        #node Group Output
        group_output = nodegroup_455.nodes.new("NodeGroupOutput")
        group_output.name = "Group Output"
        group_output.is_active_output = True
        #nodegroup_455 outputs
        #output Normal Map Output
        compat.new_group_socket(nodegroup_455, 'OUTPUT', 'NodeSocketVector', "Normal Map Output", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Gloss from _bump R
        compat.new_group_socket(nodegroup_455, 'OUTPUT', 'NodeSocketFloat', "Gloss from _bump R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #Set parents
        combine_color.parent = frame_002
        separate_color_002.parent = frame_002
        separate_color_001.parent = frame_002
        math_005.parent = frame_002
        math_006.parent = frame_002
        math_007.parent = frame_002
        math_015.parent = frame_002
        math_016.parent = frame_002
        math_017.parent = frame_002
        math_012.parent = frame_002
        math_020.parent = frame_002
        math_019.parent = frame_002
        math_008.parent = frame_002
        math_002.parent = frame_002
        math_003.parent = frame_002
        math_010.parent = frame_002
        math_011.parent = frame_002
        math_009.parent = frame_002
        value.parent = frame_002
        math_013.parent = frame_002
        math_004.parent = frame_002
        math_014.parent = frame_002
        math_018.parent = frame_002
        math_021.parent = frame_002
        clamp_001.parent = frame_002
        clamp_003.parent = frame_002
        math_022.parent = frame_002
        math_023.parent = frame_002
        separate_color_003.parent = frame_002
        combine_color_001.parent = frame_002
        invert_002.parent = frame_002
        reroute.parent = frame_002
        reroute_001.parent = frame_002
        clamp_002.parent = frame_002

        #Set locations
        frame_002.location = (170.49169921875, 2138.115234375)
        group_input.location = (-2621.574951171875, -225.74722290039062)
        combine_color.location = (-1879.188720703125, -2048.189453125)
        separate_color_002.location = (-1890.830322265625, -2542.2998046875)
        separate_color_001.location = (-1622.8408203125, -2150.80517578125)
        math_005.location = (-1068.428955078125, -2220.803466796875)
        math_006.location = (-1067.1849365234375, -2396.912109375)
        math_007.location = (-1073.8822021484375, -2581.428955078125)
        math_015.location = (-503.464599609375, -2447.1875)
        math_016.location = (-414.07684326171875, -1995.7515869140625)
        math_017.location = (-144.9731903076172, -1914.759765625)
        math_012.location = (293.3212585449219, -1623.029296875)
        math_020.location = (872.739013671875, -2317.112060546875)
        math_019.location = (873.1322021484375, -2146.251220703125)
        math_008.location = (1081.95703125, -2506.72021484375)
        math_002.location = (1084.4593505859375, -2302.380859375)
        math_003.location = (1088.4998779296875, -2121.02490234375)
        math_010.location = (1266.4345703125, -2301.489501953125)
        math_011.location = (1275.18017578125, -2126.584228515625)
        math_009.location = (1265.0703125, -2506.4013671875)
        value.location = (-137.1250762939453, -1701.7254638671875)
        math_013.location = (-798.0845336914062, -2078.77099609375)
        math_004.location = (-1623.9873046875, -2682.83203125)
        math_014.location = (-1622.9664306640625, -2507.813720703125)
        math_018.location = (-1622.5611572265625, -2342.939697265625)
        math_021.location = (873.345703125, -2498.90185546875)
        clamp_001.location = (1485.5728759765625, -2300.649169921875)
        clamp_003.location = (1484.3089599609375, -2130.685546875)
        math_022.location = (56.630958557128906, -1835.954345703125)
        math_023.location = (-623.08984375, -2258.69482421875)
        separate_color_003.location = (-2601.67822265625, -2105.769775390625)
        combine_color_001.location = (2047.171142578125, -2272.985107421875)
        invert_002.location = (1729.156494140625, -2734.548583984375)
        reroute.location = (-2529.99853515625, -2848.2314453125)
        reroute_001.location = (312.22705078125, -2848.86962890625)
        clamp_002.location = (1480.5809326171875, -2509.57080078125)
        group_output.location = (2681.559326171875, 132.83609008789062)

        #Set dimensions
        frame_002.width, frame_002.height = 4849.0, 1293.75439453125
        group_input.width, group_input.height = 140.0, 100.0
        combine_color.width, combine_color.height = 140.0, 100.0
        separate_color_002.width, separate_color_002.height = 140.0, 100.0
        separate_color_001.width, separate_color_001.height = 140.0, 100.0
        math_005.width, math_005.height = 140.0, 100.0
        math_006.width, math_006.height = 140.0, 100.0
        math_007.width, math_007.height = 140.0, 100.0
        math_015.width, math_015.height = 140.0, 100.0
        math_016.width, math_016.height = 140.0, 100.0
        math_017.width, math_017.height = 140.0, 100.0
        math_012.width, math_012.height = 140.0, 100.0
        math_020.width, math_020.height = 140.0, 100.0
        math_019.width, math_019.height = 140.0, 100.0
        math_008.width, math_008.height = 140.0, 100.0
        math_002.width, math_002.height = 140.0, 100.0
        math_003.width, math_003.height = 140.0, 100.0
        math_010.width, math_010.height = 140.0, 100.0
        math_011.width, math_011.height = 140.0, 100.0
        math_009.width, math_009.height = 140.0, 100.0
        value.width, value.height = 140.0, 100.0
        math_013.width, math_013.height = 140.0, 100.0
        math_004.width, math_004.height = 140.0, 100.0
        math_014.width, math_014.height = 140.0, 100.0
        math_018.width, math_018.height = 140.0, 100.0
        math_021.width, math_021.height = 140.0, 100.0
        clamp_001.width, clamp_001.height = 140.0, 100.0
        clamp_003.width, clamp_003.height = 140.0, 100.0
        math_022.width, math_022.height = 140.0, 100.0
        math_023.width, math_023.height = 140.0, 100.0
        separate_color_003.width, separate_color_003.height = 140.0, 100.0
        combine_color_001.width, combine_color_001.height = 140.0, 100.0
        invert_002.width, invert_002.height = 140.0, 100.0
        reroute.width, reroute.height = 100.0, 100.0
        reroute_001.width, reroute_001.height = 100.0, 100.0
        clamp_002.width, clamp_002.height = 140.0, 100.0
        group_output.width, group_output.height = 140.0, 100.0

        #initialize nodegroup_455 links
        #clamp_001.Result -> invert_002.Color
        nodegroup_455.links.new(clamp_001.outputs[0], invert_002.inputs[1])
        #clamp_002.Result -> combine_color_001.Blue
        nodegroup_455.links.new(clamp_002.outputs[0], combine_color_001.inputs[2])
        #math_007.Value -> math_015.Value
        nodegroup_455.links.new(math_007.outputs[0], math_015.inputs[1])
        #math_012.Value -> math_021.Value
        nodegroup_455.links.new(math_012.outputs[0], math_021.inputs[1])
        #separate_color_002.Red -> math_018.Value
        nodegroup_455.links.new(separate_color_002.outputs[0], math_018.inputs[0])
        #math_009.Value -> clamp_002.Value
        nodegroup_455.links.new(math_009.outputs[0], clamp_002.inputs[0])
        #math_015.Value -> math_017.Value
        nodegroup_455.links.new(math_015.outputs[0], math_017.inputs[1])
        #math_020.Value -> math_002.Value
        nodegroup_455.links.new(math_020.outputs[0], math_002.inputs[0])
        #separate_color_003.Green -> combine_color.Blue
        nodegroup_455.links.new(separate_color_003.outputs[1], combine_color.inputs[2])
        #separate_color_001.Blue -> math_007.Value
        nodegroup_455.links.new(separate_color_001.outputs[2], math_007.inputs[0])
        #math_023.Value -> math_016.Value
        nodegroup_455.links.new(math_023.outputs[0], math_016.inputs[1])
        #math_013.Value -> math_016.Value
        nodegroup_455.links.new(math_013.outputs[0], math_016.inputs[0])
        #value.Value -> math_012.Value
        nodegroup_455.links.new(value.outputs[0], math_012.inputs[0])
        #separate_color_001.Green -> math_006.Value
        nodegroup_455.links.new(separate_color_001.outputs[1], math_006.inputs[0])
        #math_011.Value -> clamp_003.Value
        nodegroup_455.links.new(math_011.outputs[0], clamp_003.inputs[0])
        #math_003.Value -> math_011.Value
        nodegroup_455.links.new(math_003.outputs[0], math_011.inputs[0])
        #clamp_003.Result -> combine_color_001.Red
        nodegroup_455.links.new(clamp_003.outputs[0], combine_color_001.inputs[0])
        #separate_color_002.Blue -> math_004.Value
        nodegroup_455.links.new(separate_color_002.outputs[2], math_004.inputs[0])
        #math_017.Value -> math_022.Value
        nodegroup_455.links.new(math_017.outputs[0], math_022.inputs[0])
        #math_006.Value -> math_020.Value
        nodegroup_455.links.new(math_006.outputs[0], math_020.inputs[0])
        #math_002.Value -> math_010.Value
        nodegroup_455.links.new(math_002.outputs[0], math_010.inputs[0])
        #math_008.Value -> math_009.Value
        nodegroup_455.links.new(math_008.outputs[0], math_009.inputs[0])
        #math_007.Value -> math_015.Value
        nodegroup_455.links.new(math_007.outputs[0], math_015.inputs[0])
        #separate_color_001.Red -> math_005.Value
        nodegroup_455.links.new(separate_color_001.outputs[0], math_005.inputs[0])
        #math_005.Value -> math_013.Value
        nodegroup_455.links.new(math_005.outputs[0], math_013.inputs[1])
        #combine_color.Color -> separate_color_001.Color
        nodegroup_455.links.new(combine_color.outputs[0], separate_color_001.inputs[0])
        #math_012.Value -> math_019.Value
        nodegroup_455.links.new(math_012.outputs[0], math_019.inputs[1])
        #math_022.Value -> math_012.Value
        nodegroup_455.links.new(math_022.outputs[0], math_012.inputs[1])
        #math_014.Value -> math_006.Value
        nodegroup_455.links.new(math_014.outputs[0], math_006.inputs[1])
        #math_018.Value -> math_005.Value
        nodegroup_455.links.new(math_018.outputs[0], math_005.inputs[1])
        #math_005.Value -> math_019.Value
        nodegroup_455.links.new(math_005.outputs[0], math_019.inputs[0])
        #math_007.Value -> math_021.Value
        nodegroup_455.links.new(math_007.outputs[0], math_021.inputs[0])
        #math_006.Value -> math_023.Value
        nodegroup_455.links.new(math_006.outputs[0], math_023.inputs[0])
        #math_012.Value -> math_020.Value
        nodegroup_455.links.new(math_012.outputs[0], math_020.inputs[1])
        #math_021.Value -> math_008.Value
        nodegroup_455.links.new(math_021.outputs[0], math_008.inputs[0])
        #math_005.Value -> math_013.Value
        nodegroup_455.links.new(math_005.outputs[0], math_013.inputs[0])
        #separate_color_002.Green -> math_014.Value
        nodegroup_455.links.new(separate_color_002.outputs[1], math_014.inputs[0])
        #math_006.Value -> math_023.Value
        nodegroup_455.links.new(math_006.outputs[0], math_023.inputs[1])
        #math_004.Value -> math_007.Value
        nodegroup_455.links.new(math_004.outputs[0], math_007.inputs[1])
        #math_016.Value -> math_017.Value
        nodegroup_455.links.new(math_016.outputs[0], math_017.inputs[0])
        #math_010.Value -> clamp_001.Value
        nodegroup_455.links.new(math_010.outputs[0], clamp_001.inputs[0])
        #invert_002.Color -> combine_color_001.Green
        nodegroup_455.links.new(invert_002.outputs[0], combine_color_001.inputs[1])
        #math_019.Value -> math_003.Value
        nodegroup_455.links.new(math_019.outputs[0], math_003.inputs[0])
        #separate_color_003.Blue -> combine_color.Green
        nodegroup_455.links.new(separate_color_003.outputs[2], combine_color.inputs[1])
        #group_input.alpha from _bump -> combine_color.Red
        nodegroup_455.links.new(group_input.outputs[1], combine_color.inputs[0])
        #group_input._bump# texture -> separate_color_002.Color
        nodegroup_455.links.new(group_input.outputs[2], separate_color_002.inputs[0])
        #group_input._bump texture -> separate_color_003.Color
        nodegroup_455.links.new(group_input.outputs[0], separate_color_003.inputs[0])
        #separate_color_003.Red -> group_output.Gloss from _bump R
        nodegroup_455.links.new(separate_color_003.outputs[0], group_output.inputs[1])
        #group_input.Convert Y normal -> reroute.Input
        nodegroup_455.links.new(group_input.outputs[3], reroute.inputs[0])
        #reroute.Output -> reroute_001.Input
        nodegroup_455.links.new(reroute.outputs[0], reroute_001.inputs[0])
        #reroute_001.Output -> invert_002.Fac
        nodegroup_455.links.new(reroute_001.outputs[0], invert_002.inputs[0])
        #combine_color_001.Color -> group_output.Normal Map Output
        nodegroup_455.links.new(combine_color_001.outputs[0], group_output.inputs[0])
        return nodegroup_455

    nodegroup_455 = nodegroup_455_node_group()

    #initialize NodeGroup.456 node group
    def nodegroup_456_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.456")
        if existing is not None:
            return existing
        nodegroup_456 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.456")

        #initialize nodegroup_456 nodes
        #node Frame.002
        frame_002_1 = nodegroup_456.nodes.new("NodeFrame")
        frame_002_1.name = "Frame.002"
        frame_002_1.label_size = 20
        frame_002_1.shrink = True

        #node Group Input
        group_input_1 = nodegroup_456.nodes.new("NodeGroupInput")
        group_input_1.name = "Group Input"
        #nodegroup_456 inputs
        #input _bump texture
        compat.new_group_socket(nodegroup_456, 'INPUT', 'NodeSocketColor', "_bump texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input alpha from _bump
        compat.new_group_socket(nodegroup_456, 'INPUT', 'NodeSocketFloatFactor', "alpha from _bump", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input _bump# texture
        compat.new_group_socket(nodegroup_456, 'INPUT', 'NodeSocketColor', "_bump# texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Convert Y normal
        compat.new_group_socket(nodegroup_456, 'INPUT', 'NodeSocketFloatFactor', "Convert Y normal", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')



        #node Combine Color
        combine_color_1 = nodegroup_456.nodes.new("ShaderNodeCombineColor")
        combine_color_1.name = "Combine Color"
        combine_color_1.mode = 'RGB'

        #node Separate Color.002
        separate_color_002_1 = nodegroup_456.nodes.new("ShaderNodeSeparateColor")
        separate_color_002_1.name = "Separate Color.002"
        separate_color_002_1.mode = 'RGB'

        #node Separate Color.001
        separate_color_001_1 = nodegroup_456.nodes.new("ShaderNodeSeparateColor")
        separate_color_001_1.name = "Separate Color.001"
        separate_color_001_1.mode = 'RGB'

        #node Math.005
        math_005_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_005_1.name = "Math.005"
        math_005_1.operation = 'ADD'
        math_005_1.use_clamp = False
        #Value_002
        math_005_1.inputs[2].default_value = 0.5

        #node Math.006
        math_006_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_006_1.name = "Math.006"
        math_006_1.operation = 'ADD'
        math_006_1.use_clamp = False
        #Value_002
        math_006_1.inputs[2].default_value = 0.5

        #node Math.007
        math_007_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_007_1.name = "Math.007"
        math_007_1.operation = 'ADD'
        math_007_1.use_clamp = False
        #Value_002
        math_007_1.inputs[2].default_value = 0.5

        #node Math.015
        math_015_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_015_1.name = "Math.015"
        math_015_1.operation = 'MULTIPLY'
        math_015_1.use_clamp = False
        #Value_002
        math_015_1.inputs[2].default_value = 0.5

        #node Math.016
        math_016_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_016_1.name = "Math.016"
        math_016_1.operation = 'ADD'
        math_016_1.use_clamp = False
        #Value_002
        math_016_1.inputs[2].default_value = 0.5

        #node Math.017
        math_017_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_017_1.name = "Math.017"
        math_017_1.operation = 'ADD'
        math_017_1.use_clamp = False
        #Value_002
        math_017_1.inputs[2].default_value = 0.5

        #node Math.012
        math_012_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_012_1.name = "Math.012"
        math_012_1.operation = 'DIVIDE'
        math_012_1.use_clamp = False
        #Value_002
        math_012_1.inputs[2].default_value = 0.5

        #node Math.020
        math_020_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_020_1.name = "Math.020"
        math_020_1.operation = 'MULTIPLY'
        math_020_1.use_clamp = False
        #Value_002
        math_020_1.inputs[2].default_value = 0.5

        #node Math.019
        math_019_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_019_1.name = "Math.019"
        math_019_1.operation = 'MULTIPLY'
        math_019_1.use_clamp = False
        #Value_002
        math_019_1.inputs[2].default_value = 0.5

        #node Math.008
        math_008_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_008_1.name = "Math.008"
        math_008_1.operation = 'MULTIPLY'
        math_008_1.use_clamp = False
        #Value_001
        math_008_1.inputs[1].default_value = 0.5
        #Value_002
        math_008_1.inputs[2].default_value = 0.5

        #node Math.002
        math_002_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_002_1.name = "Math.002"
        math_002_1.operation = 'MULTIPLY'
        math_002_1.use_clamp = False
        #Value_001
        math_002_1.inputs[1].default_value = 0.5
        #Value_002
        math_002_1.inputs[2].default_value = 0.5

        #node Math.003
        math_003_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_003_1.name = "Math.003"
        math_003_1.operation = 'MULTIPLY'
        math_003_1.use_clamp = False
        #Value_001
        math_003_1.inputs[1].default_value = 0.5
        #Value_002
        math_003_1.inputs[2].default_value = 0.5

        #node Math.010
        math_010_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_010_1.name = "Math.010"
        math_010_1.operation = 'ADD'
        math_010_1.use_clamp = False
        #Value_001
        math_010_1.inputs[1].default_value = 0.5
        #Value_002
        math_010_1.inputs[2].default_value = 0.5

        #node Math.011
        math_011_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_011_1.name = "Math.011"
        math_011_1.operation = 'ADD'
        math_011_1.use_clamp = False
        #Value_001
        math_011_1.inputs[1].default_value = 0.5
        #Value_002
        math_011_1.inputs[2].default_value = 0.5

        #node Math.009
        math_009_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_009_1.name = "Math.009"
        math_009_1.operation = 'ADD'
        math_009_1.use_clamp = False
        #Value_001
        math_009_1.inputs[1].default_value = 0.5
        #Value_002
        math_009_1.inputs[2].default_value = 0.5

        #node Value
        value_1 = nodegroup_456.nodes.new("ShaderNodeValue")
        value_1.name = "Value"

        value_1.outputs[0].default_value = 1.0
        #node Math.013
        math_013_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_013_1.name = "Math.013"
        math_013_1.operation = 'MULTIPLY'
        math_013_1.use_clamp = False
        #Value_002
        math_013_1.inputs[2].default_value = 0.5

        #node Math.004
        math_004_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_004_1.name = "Math.004"
        math_004_1.operation = 'SUBTRACT'
        math_004_1.use_clamp = False
        #Value_001
        math_004_1.inputs[1].default_value = 1.0
        #Value_002
        math_004_1.inputs[2].default_value = 0.5

        #node Math.014
        math_014_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_014_1.name = "Math.014"
        math_014_1.operation = 'SUBTRACT'
        math_014_1.use_clamp = False
        #Value_001
        math_014_1.inputs[1].default_value = 1.0
        #Value_002
        math_014_1.inputs[2].default_value = 0.5

        #node Math.018
        math_018_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_018_1.name = "Math.018"
        math_018_1.operation = 'SUBTRACT'
        math_018_1.use_clamp = False
        #Value_001
        math_018_1.inputs[1].default_value = 1.0
        #Value_002
        math_018_1.inputs[2].default_value = 0.5

        #node Math.021
        math_021_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_021_1.name = "Math.021"
        math_021_1.operation = 'MULTIPLY'
        math_021_1.use_clamp = False
        #Value_002
        math_021_1.inputs[2].default_value = 0.5

        #node Clamp.002
        clamp_002_1 = nodegroup_456.nodes.new("ShaderNodeClamp")
        clamp_002_1.name = "Clamp.002"
        clamp_002_1.clamp_type = 'MINMAX'
        #Min
        clamp_002_1.inputs[1].default_value = 0.0
        #Max
        clamp_002_1.inputs[2].default_value = 1.0

        #node Clamp.001
        clamp_001_1 = nodegroup_456.nodes.new("ShaderNodeClamp")
        clamp_001_1.name = "Clamp.001"
        clamp_001_1.clamp_type = 'MINMAX'
        #Min
        clamp_001_1.inputs[1].default_value = 0.0
        #Max
        clamp_001_1.inputs[2].default_value = 1.0

        #node Clamp.003
        clamp_003_1 = nodegroup_456.nodes.new("ShaderNodeClamp")
        clamp_003_1.name = "Clamp.003"
        clamp_003_1.clamp_type = 'MINMAX'
        #Min
        clamp_003_1.inputs[1].default_value = 0.0
        #Max
        clamp_003_1.inputs[2].default_value = 1.0

        #node Math.022
        math_022_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_022_1.name = "Math.022"
        math_022_1.operation = 'SQRT'
        math_022_1.use_clamp = False
        #Value_001
        math_022_1.inputs[1].default_value = 0.5
        #Value_002
        math_022_1.inputs[2].default_value = 0.5

        #node Math.023
        math_023_1 = nodegroup_456.nodes.new("ShaderNodeMath")
        math_023_1.name = "Math.023"
        math_023_1.operation = 'MULTIPLY'
        math_023_1.use_clamp = False
        #Value_002
        math_023_1.inputs[2].default_value = 0.5

        #node Separate Color.003
        separate_color_003_1 = nodegroup_456.nodes.new("ShaderNodeSeparateColor")
        separate_color_003_1.name = "Separate Color.003"
        separate_color_003_1.mode = 'RGB'

        #node Combine Color.001
        combine_color_001_1 = nodegroup_456.nodes.new("ShaderNodeCombineColor")
        combine_color_001_1.name = "Combine Color.001"
        combine_color_001_1.mode = 'RGB'

        #node Invert.002
        invert_002_1 = nodegroup_456.nodes.new("ShaderNodeInvert")
        invert_002_1.name = "Invert.002"

        #node Reroute
        reroute_1 = nodegroup_456.nodes.new("NodeReroute")
        reroute_1.name = "Reroute"
        #node Reroute.001
        reroute_001_1 = nodegroup_456.nodes.new("NodeReroute")
        reroute_001_1.name = "Reroute.001"
        #node Group Output
        group_output_1 = nodegroup_456.nodes.new("NodeGroupOutput")
        group_output_1.name = "Group Output"
        group_output_1.is_active_output = True
        #nodegroup_456 outputs
        #output Normal Map Output
        compat.new_group_socket(nodegroup_456, 'OUTPUT', 'NodeSocketVector', "Normal Map Output", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Gloss from _bump R
        compat.new_group_socket(nodegroup_456, 'OUTPUT', 'NodeSocketFloat', "Gloss from _bump R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #Set parents
        combine_color_1.parent = frame_002_1
        separate_color_002_1.parent = frame_002_1
        separate_color_001_1.parent = frame_002_1
        math_005_1.parent = frame_002_1
        math_006_1.parent = frame_002_1
        math_007_1.parent = frame_002_1
        math_015_1.parent = frame_002_1
        math_016_1.parent = frame_002_1
        math_017_1.parent = frame_002_1
        math_012_1.parent = frame_002_1
        math_020_1.parent = frame_002_1
        math_019_1.parent = frame_002_1
        math_008_1.parent = frame_002_1
        math_002_1.parent = frame_002_1
        math_003_1.parent = frame_002_1
        math_010_1.parent = frame_002_1
        math_011_1.parent = frame_002_1
        math_009_1.parent = frame_002_1
        value_1.parent = frame_002_1
        math_013_1.parent = frame_002_1
        math_004_1.parent = frame_002_1
        math_014_1.parent = frame_002_1
        math_018_1.parent = frame_002_1
        math_021_1.parent = frame_002_1
        clamp_002_1.parent = frame_002_1
        clamp_001_1.parent = frame_002_1
        clamp_003_1.parent = frame_002_1
        math_022_1.parent = frame_002_1
        math_023_1.parent = frame_002_1
        separate_color_003_1.parent = frame_002_1
        combine_color_001_1.parent = frame_002_1
        invert_002_1.parent = frame_002_1
        reroute_1.parent = frame_002_1
        reroute_001_1.parent = frame_002_1

        #Set locations
        frame_002_1.location = (170.49169921875, 2138.115234375)
        group_input_1.location = (-2621.574951171875, -225.74722290039062)
        combine_color_1.location = (-1879.188720703125, -2048.189453125)
        separate_color_002_1.location = (-1890.830322265625, -2542.2998046875)
        separate_color_001_1.location = (-1622.8408203125, -2150.80517578125)
        math_005_1.location = (-1068.428955078125, -2220.803466796875)
        math_006_1.location = (-1067.1849365234375, -2396.912109375)
        math_007_1.location = (-1073.8822021484375, -2581.428955078125)
        math_015_1.location = (-503.464599609375, -2447.1875)
        math_016_1.location = (-414.07684326171875, -1995.7515869140625)
        math_017_1.location = (-144.9731903076172, -1914.759765625)
        math_012_1.location = (293.3212585449219, -1623.029296875)
        math_020_1.location = (872.739013671875, -2317.112060546875)
        math_019_1.location = (873.1322021484375, -2146.251220703125)
        math_008_1.location = (1081.95703125, -2506.72021484375)
        math_002_1.location = (1084.4593505859375, -2302.380859375)
        math_003_1.location = (1088.4998779296875, -2121.02490234375)
        math_010_1.location = (1266.4345703125, -2301.489501953125)
        math_011_1.location = (1275.18017578125, -2126.584228515625)
        math_009_1.location = (1265.0703125, -2506.4013671875)
        value_1.location = (-137.1250762939453, -1701.7254638671875)
        math_013_1.location = (-798.0845336914062, -2078.77099609375)
        math_004_1.location = (-1623.9873046875, -2682.83203125)
        math_014_1.location = (-1622.9664306640625, -2507.813720703125)
        math_018_1.location = (-1622.5611572265625, -2342.939697265625)
        math_021_1.location = (873.345703125, -2498.90185546875)
        clamp_002_1.location = (1480.5809326171875, -2509.57080078125)
        clamp_001_1.location = (1485.5728759765625, -2300.649169921875)
        clamp_003_1.location = (1484.3089599609375, -2130.685546875)
        math_022_1.location = (56.630958557128906, -1835.954345703125)
        math_023_1.location = (-623.08984375, -2258.69482421875)
        separate_color_003_1.location = (-2601.67822265625, -2105.769775390625)
        combine_color_001_1.location = (2047.171142578125, -2272.985107421875)
        invert_002_1.location = (1729.156494140625, -2734.548583984375)
        reroute_1.location = (-2529.99853515625, -2848.2314453125)
        reroute_001_1.location = (312.22705078125, -2848.86962890625)
        group_output_1.location = (2681.559326171875, 132.83609008789062)

        #Set dimensions
        frame_002_1.width, frame_002_1.height = 4849.0, 1293.75439453125
        group_input_1.width, group_input_1.height = 140.0, 100.0
        combine_color_1.width, combine_color_1.height = 140.0, 100.0
        separate_color_002_1.width, separate_color_002_1.height = 140.0, 100.0
        separate_color_001_1.width, separate_color_001_1.height = 140.0, 100.0
        math_005_1.width, math_005_1.height = 140.0, 100.0
        math_006_1.width, math_006_1.height = 140.0, 100.0
        math_007_1.width, math_007_1.height = 140.0, 100.0
        math_015_1.width, math_015_1.height = 140.0, 100.0
        math_016_1.width, math_016_1.height = 140.0, 100.0
        math_017_1.width, math_017_1.height = 140.0, 100.0
        math_012_1.width, math_012_1.height = 140.0, 100.0
        math_020_1.width, math_020_1.height = 140.0, 100.0
        math_019_1.width, math_019_1.height = 140.0, 100.0
        math_008_1.width, math_008_1.height = 140.0, 100.0
        math_002_1.width, math_002_1.height = 140.0, 100.0
        math_003_1.width, math_003_1.height = 140.0, 100.0
        math_010_1.width, math_010_1.height = 140.0, 100.0
        math_011_1.width, math_011_1.height = 140.0, 100.0
        math_009_1.width, math_009_1.height = 140.0, 100.0
        value_1.width, value_1.height = 140.0, 100.0
        math_013_1.width, math_013_1.height = 140.0, 100.0
        math_004_1.width, math_004_1.height = 140.0, 100.0
        math_014_1.width, math_014_1.height = 140.0, 100.0
        math_018_1.width, math_018_1.height = 140.0, 100.0
        math_021_1.width, math_021_1.height = 140.0, 100.0
        clamp_002_1.width, clamp_002_1.height = 140.0, 100.0
        clamp_001_1.width, clamp_001_1.height = 140.0, 100.0
        clamp_003_1.width, clamp_003_1.height = 140.0, 100.0
        math_022_1.width, math_022_1.height = 140.0, 100.0
        math_023_1.width, math_023_1.height = 140.0, 100.0
        separate_color_003_1.width, separate_color_003_1.height = 140.0, 100.0
        combine_color_001_1.width, combine_color_001_1.height = 140.0, 100.0
        invert_002_1.width, invert_002_1.height = 140.0, 100.0
        reroute_1.width, reroute_1.height = 100.0, 100.0
        reroute_001_1.width, reroute_001_1.height = 100.0, 100.0
        group_output_1.width, group_output_1.height = 140.0, 100.0

        #initialize nodegroup_456 links
        #clamp_001_1.Result -> invert_002_1.Color
        nodegroup_456.links.new(clamp_001_1.outputs[0], invert_002_1.inputs[1])
        #clamp_002_1.Result -> combine_color_001_1.Blue
        nodegroup_456.links.new(clamp_002_1.outputs[0], combine_color_001_1.inputs[2])
        #math_007_1.Value -> math_015_1.Value
        nodegroup_456.links.new(math_007_1.outputs[0], math_015_1.inputs[1])
        #math_012_1.Value -> math_021_1.Value
        nodegroup_456.links.new(math_012_1.outputs[0], math_021_1.inputs[1])
        #separate_color_002_1.Red -> math_018_1.Value
        nodegroup_456.links.new(separate_color_002_1.outputs[0], math_018_1.inputs[0])
        #math_009_1.Value -> clamp_002_1.Value
        nodegroup_456.links.new(math_009_1.outputs[0], clamp_002_1.inputs[0])
        #math_015_1.Value -> math_017_1.Value
        nodegroup_456.links.new(math_015_1.outputs[0], math_017_1.inputs[1])
        #math_020_1.Value -> math_002_1.Value
        nodegroup_456.links.new(math_020_1.outputs[0], math_002_1.inputs[0])
        #separate_color_003_1.Green -> combine_color_1.Blue
        nodegroup_456.links.new(separate_color_003_1.outputs[1], combine_color_1.inputs[2])
        #separate_color_001_1.Blue -> math_007_1.Value
        nodegroup_456.links.new(separate_color_001_1.outputs[2], math_007_1.inputs[0])
        #math_023_1.Value -> math_016_1.Value
        nodegroup_456.links.new(math_023_1.outputs[0], math_016_1.inputs[1])
        #math_013_1.Value -> math_016_1.Value
        nodegroup_456.links.new(math_013_1.outputs[0], math_016_1.inputs[0])
        #value_1.Value -> math_012_1.Value
        nodegroup_456.links.new(value_1.outputs[0], math_012_1.inputs[0])
        #separate_color_001_1.Green -> math_006_1.Value
        nodegroup_456.links.new(separate_color_001_1.outputs[1], math_006_1.inputs[0])
        #math_011_1.Value -> clamp_003_1.Value
        nodegroup_456.links.new(math_011_1.outputs[0], clamp_003_1.inputs[0])
        #math_003_1.Value -> math_011_1.Value
        nodegroup_456.links.new(math_003_1.outputs[0], math_011_1.inputs[0])
        #clamp_003_1.Result -> combine_color_001_1.Red
        nodegroup_456.links.new(clamp_003_1.outputs[0], combine_color_001_1.inputs[0])
        #separate_color_002_1.Blue -> math_004_1.Value
        nodegroup_456.links.new(separate_color_002_1.outputs[2], math_004_1.inputs[0])
        #math_017_1.Value -> math_022_1.Value
        nodegroup_456.links.new(math_017_1.outputs[0], math_022_1.inputs[0])
        #math_006_1.Value -> math_020_1.Value
        nodegroup_456.links.new(math_006_1.outputs[0], math_020_1.inputs[0])
        #math_002_1.Value -> math_010_1.Value
        nodegroup_456.links.new(math_002_1.outputs[0], math_010_1.inputs[0])
        #math_008_1.Value -> math_009_1.Value
        nodegroup_456.links.new(math_008_1.outputs[0], math_009_1.inputs[0])
        #math_007_1.Value -> math_015_1.Value
        nodegroup_456.links.new(math_007_1.outputs[0], math_015_1.inputs[0])
        #separate_color_001_1.Red -> math_005_1.Value
        nodegroup_456.links.new(separate_color_001_1.outputs[0], math_005_1.inputs[0])
        #math_005_1.Value -> math_013_1.Value
        nodegroup_456.links.new(math_005_1.outputs[0], math_013_1.inputs[1])
        #combine_color_1.Color -> separate_color_001_1.Color
        nodegroup_456.links.new(combine_color_1.outputs[0], separate_color_001_1.inputs[0])
        #math_012_1.Value -> math_019_1.Value
        nodegroup_456.links.new(math_012_1.outputs[0], math_019_1.inputs[1])
        #math_022_1.Value -> math_012_1.Value
        nodegroup_456.links.new(math_022_1.outputs[0], math_012_1.inputs[1])
        #math_014_1.Value -> math_006_1.Value
        nodegroup_456.links.new(math_014_1.outputs[0], math_006_1.inputs[1])
        #math_018_1.Value -> math_005_1.Value
        nodegroup_456.links.new(math_018_1.outputs[0], math_005_1.inputs[1])
        #math_005_1.Value -> math_019_1.Value
        nodegroup_456.links.new(math_005_1.outputs[0], math_019_1.inputs[0])
        #math_007_1.Value -> math_021_1.Value
        nodegroup_456.links.new(math_007_1.outputs[0], math_021_1.inputs[0])
        #math_006_1.Value -> math_023_1.Value
        nodegroup_456.links.new(math_006_1.outputs[0], math_023_1.inputs[0])
        #math_012_1.Value -> math_020_1.Value
        nodegroup_456.links.new(math_012_1.outputs[0], math_020_1.inputs[1])
        #math_021_1.Value -> math_008_1.Value
        nodegroup_456.links.new(math_021_1.outputs[0], math_008_1.inputs[0])
        #math_005_1.Value -> math_013_1.Value
        nodegroup_456.links.new(math_005_1.outputs[0], math_013_1.inputs[0])
        #separate_color_002_1.Green -> math_014_1.Value
        nodegroup_456.links.new(separate_color_002_1.outputs[1], math_014_1.inputs[0])
        #math_006_1.Value -> math_023_1.Value
        nodegroup_456.links.new(math_006_1.outputs[0], math_023_1.inputs[1])
        #math_004_1.Value -> math_007_1.Value
        nodegroup_456.links.new(math_004_1.outputs[0], math_007_1.inputs[1])
        #math_016_1.Value -> math_017_1.Value
        nodegroup_456.links.new(math_016_1.outputs[0], math_017_1.inputs[0])
        #math_010_1.Value -> clamp_001_1.Value
        nodegroup_456.links.new(math_010_1.outputs[0], clamp_001_1.inputs[0])
        #invert_002_1.Color -> combine_color_001_1.Green
        nodegroup_456.links.new(invert_002_1.outputs[0], combine_color_001_1.inputs[1])
        #math_019_1.Value -> math_003_1.Value
        nodegroup_456.links.new(math_019_1.outputs[0], math_003_1.inputs[0])
        #separate_color_003_1.Blue -> combine_color_1.Green
        nodegroup_456.links.new(separate_color_003_1.outputs[2], combine_color_1.inputs[1])
        #group_input_1.alpha from _bump -> combine_color_1.Red
        nodegroup_456.links.new(group_input_1.outputs[1], combine_color_1.inputs[0])
        #group_input_1._bump# texture -> separate_color_002_1.Color
        nodegroup_456.links.new(group_input_1.outputs[2], separate_color_002_1.inputs[0])
        #group_input_1._bump texture -> separate_color_003_1.Color
        nodegroup_456.links.new(group_input_1.outputs[0], separate_color_003_1.inputs[0])
        #separate_color_003_1.Red -> group_output_1.Gloss from _bump R
        nodegroup_456.links.new(separate_color_003_1.outputs[0], group_output_1.inputs[1])
        #combine_color_001_1.Color -> group_output_1.Normal Map Output
        nodegroup_456.links.new(combine_color_001_1.outputs[0], group_output_1.inputs[0])
        #group_input_1.Convert Y normal -> reroute_1.Input
        nodegroup_456.links.new(group_input_1.outputs[3], reroute_1.inputs[0])
        #reroute_1.Output -> reroute_001_1.Input
        nodegroup_456.links.new(reroute_1.outputs[0], reroute_001_1.inputs[0])
        #reroute_001_1.Output -> invert_002_1.Fac
        nodegroup_456.links.new(reroute_001_1.outputs[0], invert_002_1.inputs[0])
        return nodegroup_456

    nodegroup_456 = nodegroup_456_node_group()

    #initialize NodeGroup.457 node group
    def nodegroup_457_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.457")
        if existing is not None:
            return existing
        nodegroup_457 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.457")

        #initialize nodegroup_457 nodes
        #node Invert
        invert = nodegroup_457.nodes.new("ShaderNodeInvert")
        invert.name = "Invert"

        #node Combine XYZ
        combine_xyz = nodegroup_457.nodes.new("ShaderNodeCombineXYZ")
        combine_xyz.name = "Combine XYZ"

        #node Separate XYZ
        separate_xyz = nodegroup_457.nodes.new("ShaderNodeSeparateXYZ")
        separate_xyz.name = "Separate XYZ"

        #node Group Output
        group_output_2 = nodegroup_457.nodes.new("NodeGroupOutput")
        group_output_2.name = "Group Output"
        group_output_2.is_active_output = True
        #nodegroup_457 outputs
        #output Normal Map Output
        compat.new_group_socket(nodegroup_457, 'OUTPUT', 'NodeSocketVector', "Normal Map Output", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group Input
        group_input_2 = nodegroup_457.nodes.new("NodeGroupInput")
        group_input_2.name = "Group Input"
        #nodegroup_457 inputs
        #input Normal Map Texture
        compat.new_group_socket(nodegroup_457, 'INPUT', 'NodeSocketVector', "Normal Map Texture", default_value=(0.0, 0.0, 0.0), min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Convert Y normal
        compat.new_group_socket(nodegroup_457, 'INPUT', 'NodeSocketFloatFactor', "Convert Y normal", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')




        #Set locations
        invert.location = (27.4874267578125, -3.517974853515625)
        combine_xyz.location = (221.20834350585938, -6.9814453125)
        separate_xyz.location = (-221.2083740234375, 6.9814453125)
        group_output_2.location = (411.2083435058594, 0.0)
        group_input_2.location = (-421.2083740234375, 0.0)

        #Set dimensions
        invert.width, invert.height = 140.0, 100.0
        combine_xyz.width, combine_xyz.height = 140.0, 100.0
        separate_xyz.width, separate_xyz.height = 140.0, 100.0
        group_output_2.width, group_output_2.height = 140.0, 100.0
        group_input_2.width, group_input_2.height = 140.0, 100.0

        #initialize nodegroup_457 links
        #separate_xyz.Z -> combine_xyz.Z
        nodegroup_457.links.new(separate_xyz.outputs[2], combine_xyz.inputs[2])
        #separate_xyz.X -> combine_xyz.X
        nodegroup_457.links.new(separate_xyz.outputs[0], combine_xyz.inputs[0])
        #separate_xyz.Y -> invert.Color
        nodegroup_457.links.new(separate_xyz.outputs[1], invert.inputs[1])
        #invert.Color -> combine_xyz.Y
        nodegroup_457.links.new(invert.outputs[0], combine_xyz.inputs[1])
        #group_input_2.Convert Y normal -> invert.Fac
        nodegroup_457.links.new(group_input_2.outputs[1], invert.inputs[0])
        #group_input_2.Normal Map Texture -> separate_xyz.Vector
        nodegroup_457.links.new(group_input_2.outputs[0], separate_xyz.inputs[0])
        #combine_xyz.Vector -> group_output_2.Normal Map Output
        nodegroup_457.links.new(combine_xyz.outputs[0], group_output_2.inputs[0])
        return nodegroup_457

    nodegroup_457 = nodegroup_457_node_group()

    #initialize NodeGroup.458 node group
    def nodegroup_458_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.458")
        if existing is not None:
            return existing
        nodegroup_458 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.458")

        #initialize nodegroup_458 nodes
        #node Invert
        invert_1 = nodegroup_458.nodes.new("ShaderNodeInvert")
        invert_1.name = "Invert"

        #node Combine XYZ
        combine_xyz_1 = nodegroup_458.nodes.new("ShaderNodeCombineXYZ")
        combine_xyz_1.name = "Combine XYZ"

        #node Separate XYZ
        separate_xyz_1 = nodegroup_458.nodes.new("ShaderNodeSeparateXYZ")
        separate_xyz_1.name = "Separate XYZ"

        #node Group Output
        group_output_3 = nodegroup_458.nodes.new("NodeGroupOutput")
        group_output_3.name = "Group Output"
        group_output_3.is_active_output = True
        #nodegroup_458 outputs
        #output Normal Map Output
        compat.new_group_socket(nodegroup_458, 'OUTPUT', 'NodeSocketVector', "Normal Map Output", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group Input
        group_input_3 = nodegroup_458.nodes.new("NodeGroupInput")
        group_input_3.name = "Group Input"
        #nodegroup_458 inputs
        #input Normal Map Texture
        compat.new_group_socket(nodegroup_458, 'INPUT', 'NodeSocketVector', "Normal Map Texture", default_value=(0.0, 0.0, 0.0), min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Convert Y normal
        compat.new_group_socket(nodegroup_458, 'INPUT', 'NodeSocketFloatFactor', "Convert Y normal", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')




        #Set locations
        invert_1.location = (27.4874267578125, -3.517974853515625)
        combine_xyz_1.location = (221.20834350585938, -6.9814453125)
        separate_xyz_1.location = (-221.2083740234375, 6.9814453125)
        group_output_3.location = (411.2083435058594, 0.0)
        group_input_3.location = (-421.2083740234375, 0.0)

        #Set dimensions
        invert_1.width, invert_1.height = 140.0, 100.0
        combine_xyz_1.width, combine_xyz_1.height = 140.0, 100.0
        separate_xyz_1.width, separate_xyz_1.height = 140.0, 100.0
        group_output_3.width, group_output_3.height = 140.0, 100.0
        group_input_3.width, group_input_3.height = 140.0, 100.0

        #initialize nodegroup_458 links
        #separate_xyz_1.Z -> combine_xyz_1.Z
        nodegroup_458.links.new(separate_xyz_1.outputs[2], combine_xyz_1.inputs[2])
        #separate_xyz_1.X -> combine_xyz_1.X
        nodegroup_458.links.new(separate_xyz_1.outputs[0], combine_xyz_1.inputs[0])
        #separate_xyz_1.Y -> invert_1.Color
        nodegroup_458.links.new(separate_xyz_1.outputs[1], invert_1.inputs[1])
        #invert_1.Color -> combine_xyz_1.Y
        nodegroup_458.links.new(invert_1.outputs[0], combine_xyz_1.inputs[1])
        #group_input_3.Convert Y normal -> invert_1.Fac
        nodegroup_458.links.new(group_input_3.outputs[1], invert_1.inputs[0])
        #group_input_3.Normal Map Texture -> separate_xyz_1.Vector
        nodegroup_458.links.new(group_input_3.outputs[0], separate_xyz_1.inputs[0])
        #combine_xyz_1.Vector -> group_output_3.Normal Map Output
        nodegroup_458.links.new(combine_xyz_1.outputs[0], group_output_3.inputs[0])
        return nodegroup_458

    nodegroup_458 = nodegroup_458_node_group()

    #initialize NodeGroup.459 node group
    def nodegroup_459_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.459")
        if existing is not None:
            return existing
        nodegroup_459 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.459")

        #initialize nodegroup_459 nodes
        #node Group Input
        group_input_4 = nodegroup_459.nodes.new("NodeGroupInput")
        group_input_4.name = "Group Input"
        #nodegroup_459 inputs
        #input Base normal map
        compat.new_group_socket(nodegroup_459, 'INPUT', 'NodeSocketVector', "Base normal map", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Detail bump normal map
        compat.new_group_socket(nodegroup_459, 'INPUT', 'NodeSocketVector', "Detail bump normal map", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Normal strench
        compat.new_group_socket(nodegroup_459, 'INPUT', 'NodeSocketFloat', "Normal strench", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Normal detail strench
        compat.new_group_socket(nodegroup_459, 'INPUT', 'NodeSocketFloat', "Normal detail strench", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Enable detail
        compat.new_group_socket(nodegroup_459, 'INPUT', 'NodeSocketFloat', "Enable detail", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Enable detail bump
        compat.new_group_socket(nodegroup_459, 'INPUT', 'NodeSocketFloat', "Enable detail bump", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Normal Map.002
        normal_map_002 = nodegroup_459.nodes.new("ShaderNodeNormalMap")
        normal_map_002.name = "Normal Map.002"
        normal_map_002.space = 'TANGENT'
        normal_map_002.uv_map = ""

        #node Normal Map.001
        normal_map_001 = nodegroup_459.nodes.new("ShaderNodeNormalMap")
        normal_map_001.name = "Normal Map.001"
        normal_map_001.space = 'TANGENT'
        normal_map_001.uv_map = ""

        #node Vector Math.001
        vector_math_001 = nodegroup_459.nodes.new("ShaderNodeVectorMath")
        vector_math_001.name = "Vector Math.001"
        vector_math_001.operation = 'ADD'
        #Vector_002
        vector_math_001.inputs[2].default_value = (0.0, 0.0, 0.0)
        #Scale
        vector_math_001.inputs[3].default_value = 1.0

        #node Math
        math = nodegroup_459.nodes.new("ShaderNodeMath")
        math.name = "Math"
        math.operation = 'ADD'
        math.use_clamp = False
        #Value_002
        math.inputs[2].default_value = 0.5

        #node Math.001
        math_001 = nodegroup_459.nodes.new("ShaderNodeMath")
        math_001.name = "Math.001"
        math_001.operation = 'GREATER_THAN'
        math_001.use_clamp = False
        #Value_001
        math_001.inputs[1].default_value = 1.899999976158142
        #Value_002
        math_001.inputs[2].default_value = 0.5

        #node Group Output
        group_output_4 = nodegroup_459.nodes.new("NodeGroupOutput")
        group_output_4.label = "Complete blend normal"
        group_output_4.name = "Group Output"
        group_output_4.is_active_output = True
        #nodegroup_459 outputs
        #output Complete
        compat.new_group_socket(nodegroup_459, 'OUTPUT', 'NodeSocketVector', "Complete", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Normal Map.003
        normal_map_003 = nodegroup_459.nodes.new("ShaderNodeNormalMap")
        normal_map_003.name = "Normal Map.003"
        normal_map_003.space = 'TANGENT'
        normal_map_003.uv_map = ""

        #node Mix
        mix = nodegroup_459.nodes.new("ShaderNodeMix")
        mix.name = "Mix"
        mix.blend_type = 'MIX'
        mix.clamp_factor = False
        mix.clamp_result = False
        mix.data_type = 'VECTOR'
        mix.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix.inputs[2].default_value = 0.0
        #B_Float
        mix.inputs[3].default_value = 0.0


        #Set locations
        group_input_4.location = (-1008.0997924804688, -42.166561126708984)
        normal_map_002.location = (-439.2280578613281, -284.0854797363281)
        normal_map_001.location = (-440.7372741699219, -104.22150421142578)
        vector_math_001.location = (-159.36346435546875, -128.02545166015625)
        math.location = (-443.3047180175781, -499.75494384765625)
        math_001.location = (-200.16424560546875, -511.7972717285156)
        group_output_4.location = (1138.94921875, 379.7876281738281)
        normal_map_003.location = (-349.54510498046875, 191.58584594726562)
        mix.location = (687.4257202148438, 398.79168701171875)

        #Set dimensions
        group_input_4.width, group_input_4.height = 148.1571044921875, 100.0
        normal_map_002.width, normal_map_002.height = 150.0, 100.0
        normal_map_001.width, normal_map_001.height = 150.0, 100.0
        vector_math_001.width, vector_math_001.height = 140.0, 100.0
        math.width, math.height = 140.0, 100.0
        math_001.width, math_001.height = 140.0, 100.0
        group_output_4.width, group_output_4.height = 140.0, 100.0
        normal_map_003.width, normal_map_003.height = 150.0, 100.0
        mix.width, mix.height = 140.0, 100.0

        #initialize nodegroup_459 links
        #group_input_4.Enable detail -> math.Value
        nodegroup_459.links.new(group_input_4.outputs[4], math.inputs[0])
        #group_input_4.Enable detail bump -> math.Value
        nodegroup_459.links.new(group_input_4.outputs[5], math.inputs[1])
        #math.Value -> math_001.Value
        nodegroup_459.links.new(math.outputs[0], math_001.inputs[0])
        #math_001.Value -> mix.Factor
        nodegroup_459.links.new(math_001.outputs[0], mix.inputs[0])
        #normal_map_003.Normal -> mix.A
        nodegroup_459.links.new(normal_map_003.outputs[0], mix.inputs[6])
        #group_input_4.Detail bump normal map -> normal_map_002.Color
        nodegroup_459.links.new(group_input_4.outputs[1], normal_map_002.inputs[1])
        #group_input_4.Base normal map -> normal_map_001.Color
        nodegroup_459.links.new(group_input_4.outputs[0], normal_map_001.inputs[1])
        #group_input_4.Normal detail strench -> normal_map_002.Strength
        nodegroup_459.links.new(group_input_4.outputs[3], normal_map_002.inputs[0])
        #group_input_4.Normal strench -> normal_map_001.Strength
        nodegroup_459.links.new(group_input_4.outputs[2], normal_map_001.inputs[0])
        #normal_map_001.Normal -> vector_math_001.Vector
        nodegroup_459.links.new(normal_map_001.outputs[0], vector_math_001.inputs[0])
        #normal_map_002.Normal -> vector_math_001.Vector
        nodegroup_459.links.new(normal_map_002.outputs[0], vector_math_001.inputs[1])
        #vector_math_001.Vector -> mix.B
        nodegroup_459.links.new(vector_math_001.outputs[0], mix.inputs[7])
        #group_input_4.Base normal map -> normal_map_003.Color
        nodegroup_459.links.new(group_input_4.outputs[0], normal_map_003.inputs[1])
        #group_input_4.Normal strench -> normal_map_003.Strength
        nodegroup_459.links.new(group_input_4.outputs[2], normal_map_003.inputs[0])
        #normal_map_003.Normal -> mix.A
        nodegroup_459.links.new(normal_map_003.outputs[0], mix.inputs[4])
        #vector_math_001.Vector -> mix.B
        nodegroup_459.links.new(vector_math_001.outputs[0], mix.inputs[5])
        #mix.Result -> group_output_4.Complete
        nodegroup_459.links.new(mix.outputs[1], group_output_4.inputs[0])
        return nodegroup_459

    nodegroup_459 = nodegroup_459_node_group()

    #initialize NodeGroup.465 node group
    def nodegroup_465_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.465")
        if existing is not None:
            return existing
        nodegroup_465 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.465")

        #initialize nodegroup_465 nodes
        #node Separate Color
        separate_color = nodegroup_465.nodes.new("ShaderNodeSeparateColor")
        separate_color.name = "Separate Color"
        separate_color.mode = 'RGB'

        #node Math.002
        math_002_2 = nodegroup_465.nodes.new("ShaderNodeMath")
        math_002_2.name = "Math.002"
        math_002_2.operation = 'MULTIPLY'
        math_002_2.use_clamp = False
        #Value_002
        math_002_2.inputs[2].default_value = 0.5

        #node Group Input
        group_input_5 = nodegroup_465.nodes.new("NodeGroupInput")
        group_input_5.name = "Group Input"
        #nodegroup_465 inputs
        #input Diffuse
        compat.new_group_socket(nodegroup_465, 'INPUT', 'NodeSocketColor', "Diffuse", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input RGB Detail
        compat.new_group_socket(nodegroup_465, 'INPUT', 'NodeSocketColor', "RGB Detail", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Bright
        compat.new_group_socket(nodegroup_465, 'INPUT', 'NodeSocketFloat', "Bright", default_value=0.0, min_value=-100.0, max_value=100.0, attribute_domain='POINT')

        #input Contrast
        compat.new_group_socket(nodegroup_465, 'INPUT', 'NodeSocketFloat', "Contrast", default_value=0.0, min_value=-100.0, max_value=100.0, attribute_domain='POINT')



        #node Separate Color.001
        separate_color_001_2 = nodegroup_465.nodes.new("ShaderNodeSeparateColor")
        separate_color_001_2.name = "Separate Color.001"
        separate_color_001_2.mode = 'RGB'

        #node Math.003
        math_003_2 = nodegroup_465.nodes.new("ShaderNodeMath")
        math_003_2.name = "Math.003"
        math_003_2.operation = 'MULTIPLY'
        math_003_2.use_clamp = False
        #Value_002
        math_003_2.inputs[2].default_value = 0.5

        #node Group Output
        group_output_5 = nodegroup_465.nodes.new("NodeGroupOutput")
        group_output_5.name = "Group Output"
        group_output_5.is_active_output = True
        #nodegroup_465 outputs
        #output Combined texture
        compat.new_group_socket(nodegroup_465, 'OUTPUT', 'NodeSocketColor', "Combined texture", default_value=(0.0, 0.0, 0.0, 0.0), attribute_domain='POINT')



        #node Math.001
        math_001_1 = nodegroup_465.nodes.new("ShaderNodeMath")
        math_001_1.name = "Math.001"
        math_001_1.operation = 'MULTIPLY'
        math_001_1.use_clamp = False
        #Value_002
        math_001_1.inputs[2].default_value = 0.5

        #node Math.004
        math_004_2 = nodegroup_465.nodes.new("ShaderNodeMath")
        math_004_2.name = "Math.004"
        math_004_2.operation = 'MULTIPLY'
        math_004_2.use_clamp = False
        #Value_001
        math_004_2.inputs[1].default_value = 2.0
        #Value_002
        math_004_2.inputs[2].default_value = 0.5

        #node Math.005
        math_005_2 = nodegroup_465.nodes.new("ShaderNodeMath")
        math_005_2.name = "Math.005"
        math_005_2.operation = 'MULTIPLY'
        math_005_2.use_clamp = False
        #Value_001
        math_005_2.inputs[1].default_value = 2.0
        #Value_002
        math_005_2.inputs[2].default_value = 0.5

        #node Math.006
        math_006_2 = nodegroup_465.nodes.new("ShaderNodeMath")
        math_006_2.name = "Math.006"
        math_006_2.operation = 'MULTIPLY'
        math_006_2.use_clamp = False
        #Value_001
        math_006_2.inputs[1].default_value = 2.0
        #Value_002
        math_006_2.inputs[2].default_value = 0.5

        #node Combine Color.001
        combine_color_001_2 = nodegroup_465.nodes.new("ShaderNodeCombineColor")
        combine_color_001_2.name = "Combine Color.001"
        combine_color_001_2.mode = 'RGB'

        #node Brightness/Contrast
        brightness_contrast = nodegroup_465.nodes.new("ShaderNodeBrightContrast")
        brightness_contrast.name = "Brightness/Contrast"


        #Set locations
        separate_color.location = (-483.2694091796875, 19.035415649414062)
        math_002_2.location = (-256.3536071777344, -26.9744873046875)
        group_input_5.location = (-1269.43017578125, -62.0616569519043)
        separate_color_001_2.location = (-484.036865234375, -151.96676635742188)
        math_003_2.location = (-253.174072265625, -200.1832275390625)
        group_output_5.location = (1107.168701171875, 38.49213409423828)
        math_001_1.location = (-259.6373596191406, 148.9635009765625)
        math_004_2.location = (-48.36486053466797, 151.82516479492188)
        math_005_2.location = (-49.441864013671875, -26.13968276977539)
        math_006_2.location = (-44.36567306518555, -197.33248901367188)
        combine_color_001_2.location = (407.6352233886719, 72.80400085449219)
        brightness_contrast.location = (-811.53271484375, -214.96224975585938)

        #Set dimensions
        separate_color.width, separate_color.height = 140.0, 100.0
        math_002_2.width, math_002_2.height = 140.0, 100.0
        group_input_5.width, group_input_5.height = 140.0, 100.0
        separate_color_001_2.width, separate_color_001_2.height = 140.0, 100.0
        math_003_2.width, math_003_2.height = 140.0, 100.0
        group_output_5.width, group_output_5.height = 140.0, 100.0
        math_001_1.width, math_001_1.height = 140.0, 100.0
        math_004_2.width, math_004_2.height = 140.0, 100.0
        math_005_2.width, math_005_2.height = 140.0, 100.0
        math_006_2.width, math_006_2.height = 140.0, 100.0
        combine_color_001_2.width, combine_color_001_2.height = 140.0, 100.0
        brightness_contrast.width, brightness_contrast.height = 140.0, 100.0

        #initialize nodegroup_465 links
        #separate_color_001_2.Red -> math_001_1.Value
        nodegroup_465.links.new(separate_color_001_2.outputs[0], math_001_1.inputs[1])
        #separate_color.Red -> math_001_1.Value
        nodegroup_465.links.new(separate_color.outputs[0], math_001_1.inputs[0])
        #math_003_2.Value -> math_006_2.Value
        nodegroup_465.links.new(math_003_2.outputs[0], math_006_2.inputs[0])
        #separate_color.Blue -> math_003_2.Value
        nodegroup_465.links.new(separate_color.outputs[2], math_003_2.inputs[0])
        #math_001_1.Value -> math_004_2.Value
        nodegroup_465.links.new(math_001_1.outputs[0], math_004_2.inputs[0])
        #separate_color_001_2.Green -> math_002_2.Value
        nodegroup_465.links.new(separate_color_001_2.outputs[1], math_002_2.inputs[1])
        #separate_color_001_2.Blue -> math_003_2.Value
        nodegroup_465.links.new(separate_color_001_2.outputs[2], math_003_2.inputs[1])
        #separate_color.Green -> math_002_2.Value
        nodegroup_465.links.new(separate_color.outputs[1], math_002_2.inputs[0])
        #math_002_2.Value -> math_005_2.Value
        nodegroup_465.links.new(math_002_2.outputs[0], math_005_2.inputs[0])
        #group_input_5.Diffuse -> separate_color.Color
        nodegroup_465.links.new(group_input_5.outputs[0], separate_color.inputs[0])
        #math_004_2.Value -> combine_color_001_2.Red
        nodegroup_465.links.new(math_004_2.outputs[0], combine_color_001_2.inputs[0])
        #math_005_2.Value -> combine_color_001_2.Green
        nodegroup_465.links.new(math_005_2.outputs[0], combine_color_001_2.inputs[1])
        #math_006_2.Value -> combine_color_001_2.Blue
        nodegroup_465.links.new(math_006_2.outputs[0], combine_color_001_2.inputs[2])
        #combine_color_001_2.Color -> group_output_5.Combined texture
        nodegroup_465.links.new(combine_color_001_2.outputs[0], group_output_5.inputs[0])
        #brightness_contrast.Color -> separate_color_001_2.Color
        nodegroup_465.links.new(brightness_contrast.outputs[0], separate_color_001_2.inputs[0])
        #group_input_5.RGB Detail -> brightness_contrast.Color
        nodegroup_465.links.new(group_input_5.outputs[1], brightness_contrast.inputs[0])
        #group_input_5.Bright -> brightness_contrast.Bright
        nodegroup_465.links.new(group_input_5.outputs[2], brightness_contrast.inputs[1])
        #group_input_5.Contrast -> brightness_contrast.Contrast
        nodegroup_465.links.new(group_input_5.outputs[3], brightness_contrast.inputs[2])
        return nodegroup_465

    nodegroup_465 = nodegroup_465_node_group()

    #initialize NodeGroup.466 node group
    def nodegroup_466_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.466")
        if existing is not None:
            return existing
        nodegroup_466 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.466")

        #initialize nodegroup_466 nodes
        #node Group.006
        group_006 = nodegroup_466.nodes.new("ShaderNodeGroup")
        group_006.label = "Combine diffuse and detail"
        group_006.name = "Group.006"
        group_006.hide = True
        group_006.node_tree = nodegroup_465

        #node Mix.003
        mix_003 = nodegroup_466.nodes.new("ShaderNodeMix")
        mix_003.name = "Mix.003"
        mix_003.hide = True
        mix_003.blend_type = 'MIX'
        mix_003.clamp_factor = True
        mix_003.clamp_result = False
        mix_003.data_type = 'RGBA'
        mix_003.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_003.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_003.inputs[2].default_value = 0.0
        #B_Float
        mix_003.inputs[3].default_value = 0.0
        #A_Vector
        mix_003.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_003.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Reroute.015
        reroute_015 = nodegroup_466.nodes.new("NodeReroute")
        reroute_015.name = "Reroute.015"
        #node Group Output
        group_output_6 = nodegroup_466.nodes.new("NodeGroupOutput")
        group_output_6.name = "Group Output"
        group_output_6.is_active_output = True
        #nodegroup_466 outputs
        #output Result
        compat.new_group_socket(nodegroup_466, 'OUTPUT', 'NodeSocketColor', "Result", default_value=(0.0, 0.0, 0.0, 0.0), attribute_domain='POINT')



        #node Group Input
        group_input_6 = nodegroup_466.nodes.new("NodeGroupInput")
        group_input_6.name = "Group Input"
        #nodegroup_466 inputs
        #input Diffuse
        compat.new_group_socket(nodegroup_466, 'INPUT', 'NodeSocketColor', "Diffuse", default_value=(1.0, 1.0, 1.0, 1.0), attribute_domain='POINT')

        #input Bright diffuse
        compat.new_group_socket(nodegroup_466, 'INPUT', 'NodeSocketFloat', "Bright diffuse", default_value=0.0, min_value=-1.0, max_value=1.0, attribute_domain='POINT')

        #input Contrast diffuse
        compat.new_group_socket(nodegroup_466, 'INPUT', 'NodeSocketFloat', "Contrast diffuse", default_value=0.0, min_value=-1.0, max_value=1.0, attribute_domain='POINT')

        #input Enable detail
        compat.new_group_socket(nodegroup_466, 'INPUT', 'NodeSocketFloatFactor', "Enable detail", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input RGB Detail
        compat.new_group_socket(nodegroup_466, 'INPUT', 'NodeSocketColor', "RGB Detail", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Bright
        compat.new_group_socket(nodegroup_466, 'INPUT', 'NodeSocketFloat', "Bright", default_value=0.0, min_value=-1.0, max_value=1.0, attribute_domain='POINT')

        #input Contrast
        compat.new_group_socket(nodegroup_466, 'INPUT', 'NodeSocketFloat', "Contrast", default_value=0.0, min_value=-1.0, max_value=1.0, attribute_domain='POINT')



        #node Brightness/Contrast
        brightness_contrast_1 = nodegroup_466.nodes.new("ShaderNodeBrightContrast")
        brightness_contrast_1.name = "Brightness/Contrast"
        brightness_contrast_1.hide = True


        #Set locations
        group_006.location = (349.7769775390625, -204.61801147460938)
        mix_003.location = (558.061767578125, -78.42228698730469)
        reroute_015.location = (265.91412353515625, -147.03338623046875)
        group_output_6.location = (788.0328369140625, -15.187492370605469)
        group_input_6.location = (-588.5294189453125, -99.40927124023438)
        brightness_contrast_1.location = (20.738323211669922, -169.80587768554688)

        #Set dimensions
        group_006.width, group_006.height = 179.066162109375, 100.0
        mix_003.width, mix_003.height = 140.0, 100.0
        reroute_015.width, reroute_015.height = 100.0, 100.0
        group_output_6.width, group_output_6.height = 140.0, 100.0
        group_input_6.width, group_input_6.height = 140.0, 100.0
        brightness_contrast_1.width, brightness_contrast_1.height = 140.0, 100.0

        #initialize nodegroup_466 links
        #reroute_015.Output -> mix_003.A
        nodegroup_466.links.new(reroute_015.outputs[0], mix_003.inputs[6])
        #reroute_015.Output -> group_006.Diffuse
        nodegroup_466.links.new(reroute_015.outputs[0], group_006.inputs[0])
        #group_006.Combined texture -> mix_003.B
        nodegroup_466.links.new(group_006.outputs[0], mix_003.inputs[7])
        #brightness_contrast_1.Color -> reroute_015.Input
        nodegroup_466.links.new(brightness_contrast_1.outputs[0], reroute_015.inputs[0])
        #group_input_6.Enable detail -> mix_003.Factor
        nodegroup_466.links.new(group_input_6.outputs[3], mix_003.inputs[0])
        #group_input_6.Contrast -> group_006.Contrast
        nodegroup_466.links.new(group_input_6.outputs[6], group_006.inputs[3])
        #group_input_6.Bright -> group_006.Bright
        nodegroup_466.links.new(group_input_6.outputs[5], group_006.inputs[2])
        #group_input_6.Diffuse -> brightness_contrast_1.Color
        nodegroup_466.links.new(group_input_6.outputs[0], brightness_contrast_1.inputs[0])
        #group_input_6.RGB Detail -> group_006.RGB Detail
        nodegroup_466.links.new(group_input_6.outputs[4], group_006.inputs[1])
        #group_input_6.Bright diffuse -> brightness_contrast_1.Bright
        nodegroup_466.links.new(group_input_6.outputs[1], brightness_contrast_1.inputs[1])
        #group_input_6.Contrast diffuse -> brightness_contrast_1.Contrast
        nodegroup_466.links.new(group_input_6.outputs[2], brightness_contrast_1.inputs[2])
        #mix_003.Result -> group_output_6.Result
        nodegroup_466.links.new(mix_003.outputs[2], group_output_6.inputs[0])
        return nodegroup_466

    nodegroup_466 = nodegroup_466_node_group()

    #initialize NodeGroup.463 node group
    def nodegroup_463_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.463")
        if existing is not None:
            return existing
        nodegroup_463 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.463")

        #initialize nodegroup_463 nodes
        #node Frame
        frame = nodegroup_463.nodes.new("NodeFrame")
        frame.label = "SubSurface Shading"
        frame.name = "Frame"
        frame.label_size = 64
        frame.shrink = True

        #node Reroute.010
        reroute_010 = nodegroup_463.nodes.new("NodeReroute")
        reroute_010.name = "Reroute.010"
        #node Reroute.011
        reroute_011 = nodegroup_463.nodes.new("NodeReroute")
        reroute_011.name = "Reroute.011"
        #node Reroute.012
        reroute_012 = nodegroup_463.nodes.new("NodeReroute")
        reroute_012.name = "Reroute.012"
        #node Add Shader.003
        add_shader_003 = nodegroup_463.nodes.new("ShaderNodeAddShader")
        add_shader_003.name = "Add Shader.003"

        #node Mix Shader.002
        mix_shader_002 = nodegroup_463.nodes.new("ShaderNodeMixShader")
        mix_shader_002.name = "Mix Shader.002"

        #node Mix Shader.003
        mix_shader_003 = nodegroup_463.nodes.new("ShaderNodeMixShader")
        mix_shader_003.name = "Mix Shader.003"

        #node Mix Shader.004
        mix_shader_004 = nodegroup_463.nodes.new("ShaderNodeMixShader")
        mix_shader_004.name = "Mix Shader.004"

        #node Add Shader.004
        add_shader_004 = nodegroup_463.nodes.new("ShaderNodeAddShader")
        add_shader_004.name = "Add Shader.004"

        #node Add Shader.005
        add_shader_005 = nodegroup_463.nodes.new("ShaderNodeAddShader")
        add_shader_005.name = "Add Shader.005"

        #node Reroute.002
        reroute_002 = nodegroup_463.nodes.new("NodeReroute")
        reroute_002.name = "Reroute.002"
        #node Reroute.003
        reroute_003 = nodegroup_463.nodes.new("NodeReroute")
        reroute_003.name = "Reroute.003"
        #node Reroute.006
        reroute_006 = nodegroup_463.nodes.new("NodeReroute")
        reroute_006.name = "Reroute.006"
        #node Reroute.007
        reroute_007 = nodegroup_463.nodes.new("NodeReroute")
        reroute_007.name = "Reroute.007"
        #node Reroute.008
        reroute_008 = nodegroup_463.nodes.new("NodeReroute")
        reroute_008.name = "Reroute.008"
        #node Add Shader.001
        add_shader_001 = nodegroup_463.nodes.new("ShaderNodeAddShader")
        add_shader_001.name = "Add Shader.001"

        #node Add Shader.002
        add_shader_002 = nodegroup_463.nodes.new("ShaderNodeAddShader")
        add_shader_002.name = "Add Shader.002"

        #node Subsurface Scattering.003
        subsurface_scattering_003 = nodegroup_463.nodes.new("ShaderNodeSubsurfaceScattering")
        subsurface_scattering_003.name = "Subsurface Scattering.003"
        compat.set_sss_falloff(subsurface_scattering_003, 'RANDOM_WALK')
        #Radius
        if 'Radius' in subsurface_scattering_003.inputs: subsurface_scattering_003.inputs['Radius'].default_value = (1.0, 0.20000000298023224, 0.10000000149011612)
        #Anisotropy
        if 'Anisotropy' in subsurface_scattering_003.inputs: subsurface_scattering_003.inputs['Anisotropy'].default_value = 0.0
        #Weight

        #node Subsurface Scattering.002
        subsurface_scattering_002 = nodegroup_463.nodes.new("ShaderNodeSubsurfaceScattering")
        subsurface_scattering_002.name = "Subsurface Scattering.002"
        compat.set_sss_falloff(subsurface_scattering_002, 'RANDOM_WALK_FIXED_RADIUS')
        #Radius
        if 'Radius' in subsurface_scattering_002.inputs: subsurface_scattering_002.inputs['Radius'].default_value = (1.0, 0.20000000298023224, 0.10000000149011612)
        #Anisotropy
        if 'Anisotropy' in subsurface_scattering_002.inputs: subsurface_scattering_002.inputs['Anisotropy'].default_value = 0.0
        #Weight

        #node Subsurface Scattering.001
        subsurface_scattering_001 = nodegroup_463.nodes.new("ShaderNodeSubsurfaceScattering")
        subsurface_scattering_001.name = "Subsurface Scattering.001"
        compat.set_sss_falloff(subsurface_scattering_001, 'BURLEY')
        #Radius
        if 'Radius' in subsurface_scattering_001.inputs: subsurface_scattering_001.inputs['Radius'].default_value = (1.0, 0.20000000298023224, 0.10000000149011612)
        #IOR
        if 'IOR' in subsurface_scattering_001.inputs: subsurface_scattering_001.inputs['IOR'].default_value = 1.399999976158142
        #Anisotropy
        if 'Anisotropy' in subsurface_scattering_001.inputs: subsurface_scattering_001.inputs['Anisotropy'].default_value = 0.0
        #Weight

        #node Group Input
        group_input_7 = nodegroup_463.nodes.new("NodeGroupInput")
        group_input_7.name = "Group Input"
        #nodegroup_463 inputs
        #input Mixer with Shader
        compat.new_group_socket(nodegroup_463, 'INPUT', 'NodeSocketShader', "Mixer with Shader", attribute_domain='POINT')

        #input Normal Map
        compat.new_group_socket(nodegroup_463, 'INPUT', 'NodeSocketVector', "Normal Map", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Diffuse for SSS
        compat.new_group_socket(nodegroup_463, 'INPUT', 'NodeSocketColor', "Diffuse for SSS", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input Selector
        compat.new_group_socket(nodegroup_463, 'INPUT', 'NodeSocketFloat', "Selector", default_value=1.0, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Scale SSS
        compat.new_group_socket(nodegroup_463, 'INPUT', 'NodeSocketFloat', "Scale SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input IOR SSS
        compat.new_group_socket(nodegroup_463, 'INPUT', 'NodeSocketFloat', "IOR SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group Output
        group_output_7 = nodegroup_463.nodes.new("NodeGroupOutput")
        group_output_7.name = "Group Output"
        group_output_7.is_active_output = True
        #nodegroup_463 outputs
        #output Combined Shader
        compat.new_group_socket(nodegroup_463, 'OUTPUT', 'NodeSocketShader', "Combined Shader", attribute_domain='POINT')



        #node Separate Color
        separate_color_1 = nodegroup_463.nodes.new("ShaderNodeSeparateColor")
        separate_color_1.name = "Separate Color"
        separate_color_1.hide = True
        separate_color_1.mode = 'RGB'

        #node Map Range
        map_range = nodegroup_463.nodes.new("ShaderNodeMapRange")
        map_range.name = "Map Range"
        map_range.hide = True
        map_range.clamp = False
        map_range.data_type = 'FLOAT'
        map_range.interpolation_type = 'SMOOTHSTEP'
        #From Min
        map_range.inputs[1].default_value = 1.0
        #From Max
        map_range.inputs[2].default_value = 3.0
        #To Min
        map_range.inputs[3].default_value = 0.0
        #To Max
        map_range.inputs[4].default_value = 1.0
        #Steps
        map_range.inputs[5].default_value = 4.0
        #Vector
        map_range.inputs[6].default_value = (0.0, 0.0, 0.0)
        #From_Min_FLOAT3
        map_range.inputs[7].default_value = (0.0, 0.0, 0.0)
        #From_Max_FLOAT3
        map_range.inputs[8].default_value = (1.0, 1.0, 1.0)
        #To_Min_FLOAT3
        map_range.inputs[9].default_value = (0.0, 0.0, 0.0)
        #To_Max_FLOAT3
        map_range.inputs[10].default_value = (1.0, 1.0, 1.0)
        #Steps_FLOAT3
        map_range.inputs[11].default_value = (4.0, 4.0, 4.0)

        #node ColorRamp
        colorramp = nodegroup_463.nodes.new("ShaderNodeValToRGB")
        colorramp.name = "ColorRamp"
        colorramp.hide = True
        colorramp.color_ramp.color_mode = 'RGB'
        colorramp.color_ramp.hue_interpolation = 'NEAR'
        colorramp.color_ramp.interpolation = 'LINEAR'

        #initialize color ramp elements
        colorramp.color_ramp.elements.remove(colorramp.color_ramp.elements[0])
        colorramp_cre_0 = colorramp.color_ramp.elements[0]
        colorramp_cre_0.position = 0.0
        colorramp_cre_0.alpha = 1.0
        colorramp_cre_0.color = (1.0, 0.0, 0.0, 1.0)

        colorramp_cre_1 = colorramp.color_ramp.elements.new(0.5)
        colorramp_cre_1.alpha = 1.0
        colorramp_cre_1.color = (0.0, 1.0, 0.0, 1.0)

        colorramp_cre_2 = colorramp.color_ramp.elements.new(1.0)
        colorramp_cre_2.alpha = 1.0
        colorramp_cre_2.color = (0.0, 0.0, 1.0, 1.0)


        #Set parents
        reroute_010.parent = frame
        reroute_011.parent = frame
        reroute_012.parent = frame
        add_shader_003.parent = frame
        mix_shader_002.parent = frame
        mix_shader_003.parent = frame
        mix_shader_004.parent = frame
        add_shader_004.parent = frame
        add_shader_005.parent = frame
        reroute_002.parent = frame
        reroute_003.parent = frame
        reroute_006.parent = frame
        reroute_007.parent = frame
        reroute_008.parent = frame
        add_shader_001.parent = frame
        add_shader_002.parent = frame
        subsurface_scattering_003.parent = frame
        subsurface_scattering_002.parent = frame
        subsurface_scattering_001.parent = frame
        separate_color_1.parent = frame
        map_range.parent = frame
        colorramp.parent = frame

        #Set locations
        frame.location = (-737.4614868164062, 833.7937622070312)
        reroute_010.location = (-705.9049072265625, -1044.2874755859375)
        reroute_011.location = (-759.592041015625, -1103.883544921875)
        reroute_012.location = (-859.4810791015625, -1175.9246826171875)
        add_shader_003.location = (1704.118896484375, -852.39892578125)
        mix_shader_002.location = (1898.15771484375, -579.1281127929688)
        mix_shader_003.location = (1926.1990966796875, -758.1737060546875)
        mix_shader_004.location = (2046.080322265625, -950.6649169921875)
        add_shader_004.location = (2153.149169921875, -489.13946533203125)
        add_shader_005.location = (2372.404052734375, -423.1900329589844)
        reroute_002.location = (747.4803466796875, -1198.8944091796875)
        reroute_003.location = (519.2964477539062, -1100.5322265625)
        reroute_006.location = (334.72454833984375, -1026.6292724609375)
        reroute_007.location = (564.2297973632812, -1260.1158447265625)
        reroute_008.location = (-763.0267333984375, -1286.922607421875)
        add_shader_001.location = (1649.4248046875, -524.2224731445312)
        add_shader_002.location = (1680.186279296875, -690.416015625)
        subsurface_scattering_003.location = (1513.458251953125, -1339.27294921875)
        subsurface_scattering_002.location = (1371.946533203125, -1074.5908203125)
        subsurface_scattering_001.location = (1164.7930908203125, -952.69921875)
        group_input_7.location = (-1834.942626953125, 0.0)
        group_output_7.location = (1855.053466796875, 0.0)
        separate_color_1.location = (299.7208251953125, -940.9454345703125)
        map_range.location = (-374.67327880859375, -949.409423828125)
        colorramp.location = (-87.89971923828125, -948.7904052734375)

        #Set dimensions
        frame.width, frame.height = 3439.942626953125, 1258.0
        reroute_010.width, reroute_010.height = 100.0, 100.0
        reroute_011.width, reroute_011.height = 100.0, 100.0
        reroute_012.width, reroute_012.height = 100.0, 100.0
        add_shader_003.width, add_shader_003.height = 140.0, 100.0
        mix_shader_002.width, mix_shader_002.height = 140.0, 100.0
        mix_shader_003.width, mix_shader_003.height = 140.0, 100.0
        mix_shader_004.width, mix_shader_004.height = 140.0, 100.0
        add_shader_004.width, add_shader_004.height = 140.0, 100.0
        add_shader_005.width, add_shader_005.height = 140.0, 100.0
        reroute_002.width, reroute_002.height = 100.0, 100.0
        reroute_003.width, reroute_003.height = 100.0, 100.0
        reroute_006.width, reroute_006.height = 100.0, 100.0
        reroute_007.width, reroute_007.height = 100.0, 100.0
        reroute_008.width, reroute_008.height = 100.0, 100.0
        add_shader_001.width, add_shader_001.height = 140.0, 100.0
        add_shader_002.width, add_shader_002.height = 140.0, 100.0
        subsurface_scattering_003.width, subsurface_scattering_003.height = 150.0, 100.0
        subsurface_scattering_002.width, subsurface_scattering_002.height = 150.0, 100.0
        subsurface_scattering_001.width, subsurface_scattering_001.height = 150.0, 100.0
        group_input_7.width, group_input_7.height = 140.0, 100.0
        group_output_7.width, group_output_7.height = 140.0, 100.0
        separate_color_1.width, separate_color_1.height = 140.0, 100.0
        map_range.width, map_range.height = 140.0, 100.0
        colorramp.width, colorramp.height = 240.0, 100.0

        #initialize nodegroup_463 links
        #reroute_003.Output -> subsurface_scattering_002.Scale
        nodegroup_463.links.new(reroute_003.outputs[0], subsurface_scattering_002.inputs['Scale'])
        #subsurface_scattering_001.BSSRDF -> add_shader_001.Shader
        nodegroup_463.links.new(subsurface_scattering_001.outputs[0], add_shader_001.inputs[1])
        #subsurface_scattering_002.BSSRDF -> add_shader_002.Shader
        nodegroup_463.links.new(subsurface_scattering_002.outputs[0], add_shader_002.inputs[1])
        #reroute_003.Output -> subsurface_scattering_003.Scale
        nodegroup_463.links.new(reroute_003.outputs[0], subsurface_scattering_003.inputs['Scale'])
        #reroute_011.Output -> reroute_003.Input
        nodegroup_463.links.new(reroute_011.outputs[0], reroute_003.inputs[0])
        #reroute_006.Output -> subsurface_scattering_001.Color
        nodegroup_463.links.new(reroute_006.outputs[0], subsurface_scattering_001.inputs['Color'])
        #mix_shader_004.Shader -> add_shader_005.Shader
        nodegroup_463.links.new(mix_shader_004.outputs[0], add_shader_005.inputs[1])
        #reroute_007.Output -> subsurface_scattering_002.IOR
        nodegroup_463.links.new(reroute_007.outputs[0], subsurface_scattering_002.inputs['IOR'])
        #reroute_012.Output -> reroute_002.Input
        nodegroup_463.links.new(reroute_012.outputs[0], reroute_002.inputs[0])
        #separate_color_1.Blue -> mix_shader_004.Fac
        nodegroup_463.links.new(separate_color_1.outputs[2], mix_shader_004.inputs[0])
        #reroute_006.Output -> subsurface_scattering_003.Color
        nodegroup_463.links.new(reroute_006.outputs[0], subsurface_scattering_003.inputs['Color'])
        #add_shader_001.Shader -> mix_shader_002.Shader
        nodegroup_463.links.new(add_shader_001.outputs[0], mix_shader_002.inputs[2])
        #separate_color_1.Green -> mix_shader_003.Fac
        nodegroup_463.links.new(separate_color_1.outputs[1], mix_shader_003.inputs[0])
        #reroute_007.Output -> subsurface_scattering_003.IOR
        nodegroup_463.links.new(reroute_007.outputs[0], subsurface_scattering_003.inputs['IOR'])
        #mix_shader_003.Shader -> add_shader_004.Shader
        nodegroup_463.links.new(mix_shader_003.outputs[0], add_shader_004.inputs[1])
        #add_shader_002.Shader -> mix_shader_003.Shader
        nodegroup_463.links.new(add_shader_002.outputs[0], mix_shader_003.inputs[2])
        #colorramp.Color -> separate_color_1.Color
        nodegroup_463.links.new(colorramp.outputs[0], separate_color_1.inputs[0])
        #reroute_002.Output -> subsurface_scattering_003.Normal
        nodegroup_463.links.new(reroute_002.outputs[0], subsurface_scattering_003.inputs['Normal'])
        #separate_color_1.Red -> mix_shader_002.Fac
        nodegroup_463.links.new(separate_color_1.outputs[0], mix_shader_002.inputs[0])
        #reroute_003.Output -> subsurface_scattering_001.Scale
        nodegroup_463.links.new(reroute_003.outputs[0], subsurface_scattering_001.inputs['Scale'])
        #map_range.Result -> colorramp.Fac
        nodegroup_463.links.new(map_range.outputs[0], colorramp.inputs[0])
        #subsurface_scattering_003.BSSRDF -> add_shader_003.Shader
        nodegroup_463.links.new(subsurface_scattering_003.outputs[0], add_shader_003.inputs[1])
        #reroute_010.Output -> reroute_006.Input
        nodegroup_463.links.new(reroute_010.outputs[0], reroute_006.inputs[0])
        #add_shader_004.Shader -> add_shader_005.Shader
        nodegroup_463.links.new(add_shader_004.outputs[0], add_shader_005.inputs[0])
        #reroute_002.Output -> subsurface_scattering_002.Normal
        nodegroup_463.links.new(reroute_002.outputs[0], subsurface_scattering_002.inputs['Normal'])
        #reroute_006.Output -> subsurface_scattering_002.Color
        nodegroup_463.links.new(reroute_006.outputs[0], subsurface_scattering_002.inputs['Color'])
        #mix_shader_002.Shader -> add_shader_004.Shader
        nodegroup_463.links.new(mix_shader_002.outputs[0], add_shader_004.inputs[0])
        #add_shader_003.Shader -> mix_shader_004.Shader
        nodegroup_463.links.new(add_shader_003.outputs[0], mix_shader_004.inputs[2])
        #reroute_008.Output -> reroute_007.Input
        nodegroup_463.links.new(reroute_008.outputs[0], reroute_007.inputs[0])
        #reroute_002.Output -> subsurface_scattering_001.Normal
        nodegroup_463.links.new(reroute_002.outputs[0], subsurface_scattering_001.inputs['Normal'])
        #group_input_7.Diffuse for SSS -> reroute_010.Input
        nodegroup_463.links.new(group_input_7.outputs[2], reroute_010.inputs[0])
        #group_input_7.Scale SSS -> reroute_011.Input
        nodegroup_463.links.new(group_input_7.outputs[4], reroute_011.inputs[0])
        #group_input_7.IOR SSS -> reroute_008.Input
        nodegroup_463.links.new(group_input_7.outputs[5], reroute_008.inputs[0])
        #group_input_7.Mixer with Shader -> add_shader_003.Shader
        nodegroup_463.links.new(group_input_7.outputs[0], add_shader_003.inputs[0])
        #group_input_7.Mixer with Shader -> add_shader_001.Shader
        nodegroup_463.links.new(group_input_7.outputs[0], add_shader_001.inputs[0])
        #group_input_7.Mixer with Shader -> add_shader_002.Shader
        nodegroup_463.links.new(group_input_7.outputs[0], add_shader_002.inputs[0])
        #group_input_7.Selector -> map_range.Value
        nodegroup_463.links.new(group_input_7.outputs[3], map_range.inputs[0])
        #group_input_7.Normal Map -> reroute_012.Input
        nodegroup_463.links.new(group_input_7.outputs[1], reroute_012.inputs[0])
        #add_shader_005.Shader -> group_output_7.Combined Shader
        nodegroup_463.links.new(add_shader_005.outputs[0], group_output_7.inputs[0])
        return nodegroup_463

    nodegroup_463 = nodegroup_463_node_group()

    #initialize NodeGroup.464 node group
    def nodegroup_464_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.464")
        if existing is not None:
            return existing
        nodegroup_464 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.464")

        #initialize nodegroup_464 nodes
        #node Glossy BSDF
        glossy_bsdf = nodegroup_464.nodes.new("ShaderNodeBsdfGlossy")
        glossy_bsdf.name = "Glossy BSDF"
        glossy_bsdf.hide = True
        glossy_bsdf.distribution = 'GGX'
        #Weight

        #node Diffuse BSDF
        diffuse_bsdf = nodegroup_464.nodes.new("ShaderNodeBsdfDiffuse")
        diffuse_bsdf.name = "Diffuse BSDF"
        diffuse_bsdf.hide = True
        #Roughness
        diffuse_bsdf.inputs['Roughness'].default_value = 0.0
        #Weight

        #node Mix Shader
        mix_shader = nodegroup_464.nodes.new("ShaderNodeMixShader")
        mix_shader.name = "Mix Shader"

        #node Mix Shader.001
        mix_shader_001 = nodegroup_464.nodes.new("ShaderNodeMixShader")
        mix_shader_001.name = "Mix Shader.001"

        #node Group Output
        group_output_8 = nodegroup_464.nodes.new("NodeGroupOutput")
        group_output_8.name = "Group Output"
        group_output_8.is_active_output = True
        #nodegroup_464 outputs
        #output Shader
        compat.new_group_socket(nodegroup_464, 'OUTPUT', 'NodeSocketShader', "Shader", attribute_domain='POINT')



        #node Mix Shader.002
        mix_shader_002_1 = nodegroup_464.nodes.new("ShaderNodeMixShader")
        mix_shader_002_1.name = "Mix Shader.002"

        #node Reroute
        reroute_2 = nodegroup_464.nodes.new("NodeReroute")
        reroute_2.name = "Reroute"
        #node Reroute.001
        reroute_001_2 = nodegroup_464.nodes.new("NodeReroute")
        reroute_001_2.name = "Reroute.001"
        #node Reroute.002
        reroute_002_1 = nodegroup_464.nodes.new("NodeReroute")
        reroute_002_1.name = "Reroute.002"
        #node Fresnel
        fresnel = nodegroup_464.nodes.new("ShaderNodeFresnel")
        fresnel.name = "Fresnel"

        #node Group Input
        group_input_8 = nodegroup_464.nodes.new("NodeGroupInput")
        group_input_8.name = "Group Input"
        #nodegroup_464 inputs
        #input Use Frensel
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketFloatFactor', "Use Frensel", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Frensel IOR
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketFloatFactor', "Frensel IOR", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Frensel NormalMap
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketFloatFactor', "Frensel NormalMap", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Enable SSS
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketFloatFactor', "Enable SSS", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Color
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketColor', "Color", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Normal Map
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketVector', "Normal Map", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Roughness
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketFloatFactor', "Roughness", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Diffuse for SSS
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketColor', "Diffuse for SSS", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input Selector SSS
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketFloat', "Selector SSS", default_value=1.0, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Scale SSS
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketFloat', "Scale SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input IOR SSS
        compat.new_group_socket(nodegroup_464, 'INPUT', 'NodeSocketFloat', "IOR SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Mix
        mix_1 = nodegroup_464.nodes.new("ShaderNodeMix")
        mix_1.name = "Mix"
        mix_1.hide = True
        mix_1.blend_type = 'MIX'
        mix_1.clamp_factor = True
        mix_1.clamp_result = False
        mix_1.data_type = 'VECTOR'
        mix_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_1.inputs[2].default_value = 0.0
        #B_Float
        mix_1.inputs[3].default_value = 0.0
        #A_Color
        mix_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Add Shader
        add_shader = nodegroup_464.nodes.new("ShaderNodeAddShader")
        add_shader.name = "Add Shader"

        #node Normal Map
        normal_map = nodegroup_464.nodes.new("ShaderNodeNormalMap")
        normal_map.name = "Normal Map"
        normal_map.hide = True
        normal_map.space = 'TANGENT'
        normal_map.uv_map = ""
        #Strength
        normal_map.inputs[0].default_value = 1.0
        #Color
        normal_map.inputs[1].default_value = (0.5, 0.5, 1.0, 1.0)

        #node Group.001
        group_001 = nodegroup_464.nodes.new("ShaderNodeGroup")
        group_001.label = "SSS Combiner"
        group_001.name = "Group.001"
        group_001.hide = True
        group_001.node_tree = nodegroup_463


        #Set locations
        glossy_bsdf.location = (-349.0985107421875, 327.24591064453125)
        diffuse_bsdf.location = (-346.97247314453125, 379.028076171875)
        mix_shader.location = (109.2346420288086, 460.05828857421875)
        mix_shader_001.location = (1113.0540771484375, 387.9302673339844)
        group_output_8.location = (1350.5078125, 414.5787353515625)
        mix_shader_002_1.location = (564.2274169921875, 579.3728637695312)
        reroute_2.location = (-750.5341796875, 627.7693481445312)
        reroute_001_2.location = (318.57696533203125, 804.994873046875)
        reroute_002_1.location = (-537.2015380859375, 471.531982421875)
        fresnel.location = (-96.358642578125, 498.3826904296875)
        group_input_8.location = (-1032.4456787109375, 182.33880615234375)
        mix_1.location = (-477.7984619140625, 435.5394592285156)
        add_shader.location = (-63.6978759765625, 677.1166381835938)
        normal_map.location = (-1397.452880859375, 458.6270751953125)
        group_001.location = (916.6370849609375, 224.04986572265625)

        #Set dimensions
        glossy_bsdf.width, glossy_bsdf.height = 150.0, 100.0
        diffuse_bsdf.width, diffuse_bsdf.height = 151.48980712890625, 100.0
        mix_shader.width, mix_shader.height = 140.0, 100.0
        mix_shader_001.width, mix_shader_001.height = 140.0, 100.0
        group_output_8.width, group_output_8.height = 140.0, 100.0
        mix_shader_002_1.width, mix_shader_002_1.height = 140.0, 100.0
        reroute_2.width, reroute_2.height = 16.0, 100.0
        reroute_001_2.width, reroute_001_2.height = 16.0, 100.0
        reroute_002_1.width, reroute_002_1.height = 16.0, 100.0
        fresnel.width, fresnel.height = 140.0, 100.0
        group_input_8.width, group_input_8.height = 140.0, 100.0
        mix_1.width, mix_1.height = 140.0, 100.0
        add_shader.width, add_shader.height = 140.0, 100.0
        normal_map.width, normal_map.height = 150.0, 100.0
        group_001.width, group_001.height = 140.0, 100.0

        #initialize nodegroup_464 links
        #diffuse_bsdf.BSDF -> add_shader.Shader
        nodegroup_464.links.new(diffuse_bsdf.outputs[0], add_shader.inputs[0])
        #glossy_bsdf.BSDF -> add_shader.Shader
        nodegroup_464.links.new(glossy_bsdf.outputs[0], add_shader.inputs[1])
        #group_001.Combined Shader -> mix_shader_001.Shader
        nodegroup_464.links.new(group_001.outputs[0], mix_shader_001.inputs[2])
        #group_input_8.Normal Map -> group_001.Normal Map
        nodegroup_464.links.new(group_input_8.outputs[5], group_001.inputs[1])
        #group_input_8.Normal Map -> glossy_bsdf.Normal
        nodegroup_464.links.new(group_input_8.outputs[5], glossy_bsdf.inputs['Normal'])
        #group_input_8.Normal Map -> diffuse_bsdf.Normal
        nodegroup_464.links.new(group_input_8.outputs[5], diffuse_bsdf.inputs['Normal'])
        #group_input_8.Selector SSS -> group_001.Selector
        nodegroup_464.links.new(group_input_8.outputs[8], group_001.inputs[3])
        #group_input_8.IOR SSS -> group_001.IOR SSS
        nodegroup_464.links.new(group_input_8.outputs[10], group_001.inputs[5])
        #group_input_8.Scale SSS -> group_001.Scale SSS
        nodegroup_464.links.new(group_input_8.outputs[9], group_001.inputs[4])
        #group_input_8.Roughness -> glossy_bsdf.Roughness
        nodegroup_464.links.new(group_input_8.outputs[6], glossy_bsdf.inputs['Roughness'])
        #group_input_8.Color -> glossy_bsdf.Color
        nodegroup_464.links.new(group_input_8.outputs[4], glossy_bsdf.inputs['Color'])
        #group_input_8.Color -> diffuse_bsdf.Color
        nodegroup_464.links.new(group_input_8.outputs[4], diffuse_bsdf.inputs['Color'])
        #group_input_8.Diffuse for SSS -> group_001.Diffuse for SSS
        nodegroup_464.links.new(group_input_8.outputs[7], group_001.inputs[2])
        #group_input_8.Enable SSS -> mix_shader_001.Fac
        nodegroup_464.links.new(group_input_8.outputs[3], mix_shader_001.inputs[0])
        #mix_shader_001.Shader -> group_output_8.Shader
        nodegroup_464.links.new(mix_shader_001.outputs[0], group_output_8.inputs[0])
        #glossy_bsdf.BSDF -> mix_shader.Shader
        nodegroup_464.links.new(glossy_bsdf.outputs[0], mix_shader.inputs[2])
        #diffuse_bsdf.BSDF -> mix_shader.Shader
        nodegroup_464.links.new(diffuse_bsdf.outputs[0], mix_shader.inputs[1])
        #fresnel.Fac -> mix_shader.Fac
        nodegroup_464.links.new(fresnel.outputs[0], mix_shader.inputs[0])
        #group_input_8.Use Frensel -> reroute_2.Input
        nodegroup_464.links.new(group_input_8.outputs[0], reroute_2.inputs[0])
        #mix_shader.Shader -> mix_shader_002_1.Shader
        nodegroup_464.links.new(mix_shader.outputs[0], mix_shader_002_1.inputs[2])
        #add_shader.Shader -> mix_shader_002_1.Shader
        nodegroup_464.links.new(add_shader.outputs[0], mix_shader_002_1.inputs[1])
        #mix_shader_002_1.Shader -> group_001.Mixer with Shader
        nodegroup_464.links.new(mix_shader_002_1.outputs[0], group_001.inputs[0])
        #mix_shader_002_1.Shader -> mix_shader_001.Shader
        nodegroup_464.links.new(mix_shader_002_1.outputs[0], mix_shader_001.inputs[1])
        #reroute_2.Output -> reroute_001_2.Input
        nodegroup_464.links.new(reroute_2.outputs[0], reroute_001_2.inputs[0])
        #reroute_001_2.Output -> mix_shader_002_1.Fac
        nodegroup_464.links.new(reroute_001_2.outputs[0], mix_shader_002_1.inputs[0])
        #reroute_002_1.Output -> fresnel.IOR
        nodegroup_464.links.new(reroute_002_1.outputs[0], fresnel.inputs[0])
        #group_input_8.Frensel IOR -> reroute_002_1.Input
        nodegroup_464.links.new(group_input_8.outputs[1], reroute_002_1.inputs[0])
        #mix_1.Result -> fresnel.Normal
        nodegroup_464.links.new(mix_1.outputs[1], fresnel.inputs[1])
        #group_input_8.Normal Map -> mix_1.B
        nodegroup_464.links.new(group_input_8.outputs[5], mix_1.inputs[5])
        #group_input_8.Frensel NormalMap -> mix_1.Factor
        nodegroup_464.links.new(group_input_8.outputs[2], mix_1.inputs[0])
        #normal_map.Normal -> mix_1.A
        nodegroup_464.links.new(normal_map.outputs[0], mix_1.inputs[4])
        return nodegroup_464

    nodegroup_464 = nodegroup_464_node_group()

    #initialize NodeGroup.460 node group
    def nodegroup_460_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.460")
        if existing is not None:
            return existing
        nodegroup_460 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.460")

        #initialize nodegroup_460 nodes
        #node Group Output
        group_output_9 = nodegroup_460.nodes.new("NodeGroupOutput")
        group_output_9.name = "Group Output"
        group_output_9.is_active_output = True
        #nodegroup_460 outputs
        #output Roughness
        compat.new_group_socket(nodegroup_460, 'OUTPUT', 'NodeSocketColor', "Roughness", default_value=(0.0, 0.0, 0.0, 0.0), attribute_domain='POINT')



        #node Math.003
        math_003_3 = nodegroup_460.nodes.new("ShaderNodeMath")
        math_003_3.name = "Math.003"
        math_003_3.operation = 'SUBTRACT'
        math_003_3.use_clamp = False
        #Value
        math_003_3.inputs[0].default_value = 1.0
        #Value_002
        math_003_3.inputs[2].default_value = 0.5

        #node Math.006
        math_006_3 = nodegroup_460.nodes.new("ShaderNodeMath")
        math_006_3.name = "Math.006"
        math_006_3.operation = 'DIVIDE'
        math_006_3.use_clamp = False
        #Value_001
        math_006_3.inputs[1].default_value = 0.5
        #Value_002
        math_006_3.inputs[2].default_value = 0.5

        #node Math.004
        math_004_3 = nodegroup_460.nodes.new("ShaderNodeMath")
        math_004_3.name = "Math.004"
        math_004_3.operation = 'MAXIMUM'
        math_004_3.use_clamp = False
        #Value_001
        math_004_3.inputs[1].default_value = 0.05000000074505806
        #Value_002
        math_004_3.inputs[2].default_value = 0.5

        #node Math.002
        math_002_3 = nodegroup_460.nodes.new("ShaderNodeMath")
        math_002_3.name = "Math.002"
        math_002_3.operation = 'POWER'
        math_002_3.use_clamp = False
        #Value_001
        math_002_3.inputs[1].default_value = 6.0
        #Value_002
        math_002_3.inputs[2].default_value = 0.5

        #node Invert Color
        invert_color = nodegroup_460.nodes.new("ShaderNodeInvert")
        invert_color.name = "Invert Color"
        #Fac
        invert_color.inputs[0].default_value = 1.0

        #node ColorRamp
        colorramp_1 = nodegroup_460.nodes.new("ShaderNodeValToRGB")
        colorramp_1.name = "ColorRamp"
        colorramp_1.color_ramp.color_mode = 'RGB'
        colorramp_1.color_ramp.hue_interpolation = 'NEAR'
        colorramp_1.color_ramp.interpolation = 'LINEAR'

        #initialize color ramp elements
        colorramp_1.color_ramp.elements.remove(colorramp_1.color_ramp.elements[0])
        colorramp_1_cre_0 = colorramp_1.color_ramp.elements[0]
        colorramp_1_cre_0.position = 0.0
        colorramp_1_cre_0.alpha = 1.0
        colorramp_1_cre_0.color = (1.0, 0.0, 0.0, 1.0)

        colorramp_1_cre_1 = colorramp_1.color_ramp.elements.new(0.5)
        colorramp_1_cre_1.alpha = 1.0
        colorramp_1_cre_1.color = (0.0, 1.0, 0.0, 1.0)

        colorramp_1_cre_2 = colorramp_1.color_ramp.elements.new(1.0)
        colorramp_1_cre_2.alpha = 1.0
        colorramp_1_cre_2.color = (0.0, 0.0, 1.0, 1.0)


        #node Map Range
        map_range_1 = nodegroup_460.nodes.new("ShaderNodeMapRange")
        map_range_1.name = "Map Range"
        map_range_1.clamp = True
        map_range_1.data_type = 'FLOAT'
        map_range_1.interpolation_type = 'SMOOTHSTEP'
        #From Min
        map_range_1.inputs[1].default_value = 1.0
        #From Max
        map_range_1.inputs[2].default_value = 3.0
        #To Min
        map_range_1.inputs[3].default_value = 0.0
        #To Max
        map_range_1.inputs[4].default_value = 1.0
        #Steps
        map_range_1.inputs[5].default_value = 4.0
        #Vector
        map_range_1.inputs[6].default_value = (0.0, 0.0, 0.0)
        #From_Min_FLOAT3
        map_range_1.inputs[7].default_value = (0.0, 0.0, 0.0)
        #From_Max_FLOAT3
        map_range_1.inputs[8].default_value = (1.0, 1.0, 1.0)
        #To_Min_FLOAT3
        map_range_1.inputs[9].default_value = (0.0, 0.0, 0.0)
        #To_Max_FLOAT3
        map_range_1.inputs[10].default_value = (1.0, 1.0, 1.0)
        #Steps_FLOAT3
        map_range_1.inputs[11].default_value = (4.0, 4.0, 4.0)

        #node Math
        math_1 = nodegroup_460.nodes.new("ShaderNodeMath")
        math_1.name = "Math"
        math_1.operation = 'SUBTRACT'
        math_1.use_clamp = False
        #Value
        math_1.inputs[0].default_value = 1.0
        #Value_002
        math_1.inputs[2].default_value = 0.5

        #node Math.001
        math_001_2 = nodegroup_460.nodes.new("ShaderNodeMath")
        math_001_2.name = "Math.001"
        math_001_2.operation = 'MULTIPLY'
        math_001_2.use_clamp = False
        #Value_001
        math_001_2.inputs[1].default_value = 0.7000000476837158
        #Value_002
        math_001_2.inputs[2].default_value = 0.5

        #node Mix.003
        mix_003_1 = nodegroup_460.nodes.new("ShaderNodeMix")
        mix_003_1.name = "Mix.003"
        mix_003_1.blend_type = 'MIX'
        mix_003_1.clamp_factor = False
        mix_003_1.clamp_result = False
        mix_003_1.data_type = 'RGBA'
        mix_003_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_003_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_003_1.inputs[2].default_value = 0.0
        #B_Float
        mix_003_1.inputs[3].default_value = 0.0
        #A_Vector
        mix_003_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_003_1.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Separate Color
        separate_color_2 = nodegroup_460.nodes.new("ShaderNodeSeparateColor")
        separate_color_2.name = "Separate Color"
        separate_color_2.mode = 'RGB'

        #node Mix.002
        mix_002 = nodegroup_460.nodes.new("ShaderNodeMix")
        mix_002.name = "Mix.002"
        mix_002.blend_type = 'MIX'
        mix_002.clamp_factor = True
        mix_002.clamp_result = False
        mix_002.data_type = 'RGBA'
        mix_002.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_002.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_002.inputs[2].default_value = 0.0
        #B_Float
        mix_002.inputs[3].default_value = 0.0
        #A_Vector
        mix_002.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_002.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Mix
        mix_2 = nodegroup_460.nodes.new("ShaderNodeMix")
        mix_2.name = "Mix"
        mix_2.blend_type = 'MIX'
        mix_2.clamp_factor = True
        mix_2.clamp_result = False
        mix_2.data_type = 'RGBA'
        mix_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_2.inputs[2].default_value = 0.0
        #B_Float
        mix_2.inputs[3].default_value = 0.0
        #A_Vector
        mix_2.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_2.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Math.007
        math_007_2 = nodegroup_460.nodes.new("ShaderNodeMath")
        math_007_2.name = "Math.007"
        math_007_2.operation = 'SQRT'
        math_007_2.use_clamp = False
        #Value_001
        math_007_2.inputs[1].default_value = 0.5
        #Value_002
        math_007_2.inputs[2].default_value = 0.5

        #node Group Input
        group_input_9 = nodegroup_460.nodes.new("NodeGroupInput")
        group_input_9.name = "Group Input"
        #nodegroup_460 inputs
        #input Input gloss
        compat.new_group_socket(nodegroup_460, 'INPUT', 'NodeSocketFloat', "Input gloss", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Select formula
        compat.new_group_socket(nodegroup_460, 'INPUT', 'NodeSocketFloat', "Select formula", default_value=1.0, min_value=1.0, max_value=3.0, attribute_domain='POINT')

        #input Enable sqrt-rough
        compat.new_group_socket(nodegroup_460, 'INPUT', 'NodeSocketFloat', "Enable sqrt-rough", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')




        #Set locations
        group_output_9.location = (1115.9761962890625, -1.7125484943389893)
        math_003_3.location = (-567.7554931640625, -107.86868286132812)
        math_006_3.location = (-564.3074340820312, -277.23492431640625)
        math_004_3.location = (-351.2453918457031, -102.07046508789062)
        math_002_3.location = (-349.7333679199219, 82.97952270507812)
        invert_color.location = (-353.52630615234375, -286.6778564453125)
        colorramp_1.location = (-343.40435791015625, -423.84954833984375)
        map_range_1.location = (-562.1928100585938, -455.3700256347656)
        math_1.location = (-567.9177856445312, 87.2588882446289)
        math_001_2.location = (-762.685791015625, 85.2015380859375)
        mix_003_1.location = (820.3511352539062, 283.0004577636719)
        separate_color_2.location = (-33.05149459838867, -337.7110595703125)
        mix_002.location = (397.95098876953125, 3.8021163940429688)
        mix_2.location = (178.3066864013672, 69.44408416748047)
        math_007_2.location = (625.1315307617188, -23.573150634765625)
        group_input_9.location = (-1486.973388671875, 192.1514129638672)

        #Set dimensions
        group_output_9.width, group_output_9.height = 140.0, 100.0
        math_003_3.width, math_003_3.height = 140.0, 100.0
        math_006_3.width, math_006_3.height = 140.0, 100.0
        math_004_3.width, math_004_3.height = 140.0, 100.0
        math_002_3.width, math_002_3.height = 140.0, 100.0
        invert_color.width, invert_color.height = 140.0, 100.0
        colorramp_1.width, colorramp_1.height = 240.0, 100.0
        map_range_1.width, map_range_1.height = 140.0, 100.0
        math_1.width, math_1.height = 140.0, 100.0
        math_001_2.width, math_001_2.height = 140.0, 100.0
        mix_003_1.width, mix_003_1.height = 140.0, 100.0
        separate_color_2.width, separate_color_2.height = 140.0, 100.0
        mix_002.width, mix_002.height = 140.0, 100.0
        mix_2.width, mix_2.height = 140.0, 100.0
        math_007_2.width, math_007_2.height = 140.0, 100.0
        group_input_9.width, group_input_9.height = 140.0, 100.0

        #initialize nodegroup_460 links
        #math_003_3.Value -> math_004_3.Value
        nodegroup_460.links.new(math_003_3.outputs[0], math_004_3.inputs[0])
        #math_1.Value -> math_002_3.Value
        nodegroup_460.links.new(math_1.outputs[0], math_002_3.inputs[0])
        #math_001_2.Value -> math_1.Value
        nodegroup_460.links.new(math_001_2.outputs[0], math_1.inputs[1])
        #group_input_9.Input gloss -> math_001_2.Value
        nodegroup_460.links.new(group_input_9.outputs[0], math_001_2.inputs[0])
        #group_input_9.Input gloss -> math_003_3.Value
        nodegroup_460.links.new(group_input_9.outputs[0], math_003_3.inputs[1])
        #group_input_9.Input gloss -> math_006_3.Value
        nodegroup_460.links.new(group_input_9.outputs[0], math_006_3.inputs[0])
        #math_006_3.Value -> invert_color.Color
        nodegroup_460.links.new(math_006_3.outputs[0], invert_color.inputs[1])
        #group_input_9.Select formula -> map_range_1.Value
        nodegroup_460.links.new(group_input_9.outputs[1], map_range_1.inputs[0])
        #map_range_1.Result -> colorramp_1.Fac
        nodegroup_460.links.new(map_range_1.outputs[0], colorramp_1.inputs[0])
        #colorramp_1.Color -> separate_color_2.Color
        nodegroup_460.links.new(colorramp_1.outputs[0], separate_color_2.inputs[0])
        #math_002_3.Value -> mix_2.A
        nodegroup_460.links.new(math_002_3.outputs[0], mix_2.inputs[6])
        #math_004_3.Value -> mix_2.B
        nodegroup_460.links.new(math_004_3.outputs[0], mix_2.inputs[7])
        #mix_2.Result -> mix_002.A
        nodegroup_460.links.new(mix_2.outputs[2], mix_002.inputs[6])
        #invert_color.Color -> mix_002.B
        nodegroup_460.links.new(invert_color.outputs[0], mix_002.inputs[7])
        #separate_color_2.Blue -> mix_002.Factor
        nodegroup_460.links.new(separate_color_2.outputs[2], mix_002.inputs[0])
        #separate_color_2.Green -> mix_2.Factor
        nodegroup_460.links.new(separate_color_2.outputs[1], mix_2.inputs[0])
        #mix_003_1.Result -> group_output_9.Roughness
        nodegroup_460.links.new(mix_003_1.outputs[2], group_output_9.inputs[0])
        #mix_002.Result -> mix_003_1.A
        nodegroup_460.links.new(mix_002.outputs[2], mix_003_1.inputs[6])
        #mix_002.Result -> math_007_2.Value
        nodegroup_460.links.new(mix_002.outputs[2], math_007_2.inputs[0])
        #math_007_2.Value -> mix_003_1.B
        nodegroup_460.links.new(math_007_2.outputs[0], mix_003_1.inputs[7])
        #group_input_9.Enable sqrt-rough -> mix_003_1.Factor
        nodegroup_460.links.new(group_input_9.outputs[2], mix_003_1.inputs[0])
        return nodegroup_460

    nodegroup_460 = nodegroup_460_node_group()

    #initialize NodeGroup.461 node group
    def nodegroup_461_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.461")
        if existing is not None:
            return existing
        nodegroup_461 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.461")

        #initialize nodegroup_461 nodes
        #node Group Output
        group_output_10 = nodegroup_461.nodes.new("NodeGroupOutput")
        group_output_10.name = "Group Output"
        group_output_10.is_active_output = True
        #nodegroup_461 outputs
        #output Roughness
        compat.new_group_socket(nodegroup_461, 'OUTPUT', 'NodeSocketColor', "Roughness", default_value=(0.0, 0.0, 0.0, 0.0), attribute_domain='POINT')



        #node Math.003
        math_003_4 = nodegroup_461.nodes.new("ShaderNodeMath")
        math_003_4.name = "Math.003"
        math_003_4.operation = 'SUBTRACT'
        math_003_4.use_clamp = False
        #Value
        math_003_4.inputs[0].default_value = 1.0
        #Value_002
        math_003_4.inputs[2].default_value = 0.5

        #node Math.006
        math_006_4 = nodegroup_461.nodes.new("ShaderNodeMath")
        math_006_4.name = "Math.006"
        math_006_4.operation = 'DIVIDE'
        math_006_4.use_clamp = False
        #Value_001
        math_006_4.inputs[1].default_value = 0.5
        #Value_002
        math_006_4.inputs[2].default_value = 0.5

        #node Math.004
        math_004_4 = nodegroup_461.nodes.new("ShaderNodeMath")
        math_004_4.name = "Math.004"
        math_004_4.operation = 'MAXIMUM'
        math_004_4.use_clamp = False
        #Value_001
        math_004_4.inputs[1].default_value = 0.05000000074505806
        #Value_002
        math_004_4.inputs[2].default_value = 0.5

        #node Math.002
        math_002_4 = nodegroup_461.nodes.new("ShaderNodeMath")
        math_002_4.name = "Math.002"
        math_002_4.operation = 'POWER'
        math_002_4.use_clamp = False
        #Value_001
        math_002_4.inputs[1].default_value = 6.0
        #Value_002
        math_002_4.inputs[2].default_value = 0.5

        #node Invert Color
        invert_color_1 = nodegroup_461.nodes.new("ShaderNodeInvert")
        invert_color_1.name = "Invert Color"
        #Fac
        invert_color_1.inputs[0].default_value = 1.0

        #node ColorRamp
        colorramp_2 = nodegroup_461.nodes.new("ShaderNodeValToRGB")
        colorramp_2.name = "ColorRamp"
        colorramp_2.color_ramp.color_mode = 'RGB'
        colorramp_2.color_ramp.hue_interpolation = 'NEAR'
        colorramp_2.color_ramp.interpolation = 'LINEAR'

        #initialize color ramp elements
        colorramp_2.color_ramp.elements.remove(colorramp_2.color_ramp.elements[0])
        colorramp_2_cre_0 = colorramp_2.color_ramp.elements[0]
        colorramp_2_cre_0.position = 0.0
        colorramp_2_cre_0.alpha = 1.0
        colorramp_2_cre_0.color = (1.0, 0.0, 0.0, 1.0)

        colorramp_2_cre_1 = colorramp_2.color_ramp.elements.new(0.5)
        colorramp_2_cre_1.alpha = 1.0
        colorramp_2_cre_1.color = (0.0, 1.0, 0.0, 1.0)

        colorramp_2_cre_2 = colorramp_2.color_ramp.elements.new(1.0)
        colorramp_2_cre_2.alpha = 1.0
        colorramp_2_cre_2.color = (0.0, 0.0, 1.0, 1.0)


        #node Map Range
        map_range_2 = nodegroup_461.nodes.new("ShaderNodeMapRange")
        map_range_2.name = "Map Range"
        map_range_2.clamp = True
        map_range_2.data_type = 'FLOAT'
        map_range_2.interpolation_type = 'SMOOTHSTEP'
        #From Min
        map_range_2.inputs[1].default_value = 1.0
        #From Max
        map_range_2.inputs[2].default_value = 3.0
        #To Min
        map_range_2.inputs[3].default_value = 0.0
        #To Max
        map_range_2.inputs[4].default_value = 1.0
        #Steps
        map_range_2.inputs[5].default_value = 4.0
        #Vector
        map_range_2.inputs[6].default_value = (0.0, 0.0, 0.0)
        #From_Min_FLOAT3
        map_range_2.inputs[7].default_value = (0.0, 0.0, 0.0)
        #From_Max_FLOAT3
        map_range_2.inputs[8].default_value = (1.0, 1.0, 1.0)
        #To_Min_FLOAT3
        map_range_2.inputs[9].default_value = (0.0, 0.0, 0.0)
        #To_Max_FLOAT3
        map_range_2.inputs[10].default_value = (1.0, 1.0, 1.0)
        #Steps_FLOAT3
        map_range_2.inputs[11].default_value = (4.0, 4.0, 4.0)

        #node Math
        math_2 = nodegroup_461.nodes.new("ShaderNodeMath")
        math_2.name = "Math"
        math_2.operation = 'SUBTRACT'
        math_2.use_clamp = False
        #Value
        math_2.inputs[0].default_value = 1.0
        #Value_002
        math_2.inputs[2].default_value = 0.5

        #node Math.001
        math_001_3 = nodegroup_461.nodes.new("ShaderNodeMath")
        math_001_3.name = "Math.001"
        math_001_3.operation = 'MULTIPLY'
        math_001_3.use_clamp = False
        #Value_001
        math_001_3.inputs[1].default_value = 0.7000000476837158
        #Value_002
        math_001_3.inputs[2].default_value = 0.5

        #node Mix.003
        mix_003_2 = nodegroup_461.nodes.new("ShaderNodeMix")
        mix_003_2.name = "Mix.003"
        mix_003_2.blend_type = 'MIX'
        mix_003_2.clamp_factor = False
        mix_003_2.clamp_result = False
        mix_003_2.data_type = 'RGBA'
        mix_003_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_003_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_003_2.inputs[2].default_value = 0.0
        #B_Float
        mix_003_2.inputs[3].default_value = 0.0
        #A_Vector
        mix_003_2.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_003_2.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Separate Color
        separate_color_3 = nodegroup_461.nodes.new("ShaderNodeSeparateColor")
        separate_color_3.name = "Separate Color"
        separate_color_3.mode = 'RGB'

        #node Mix.002
        mix_002_1 = nodegroup_461.nodes.new("ShaderNodeMix")
        mix_002_1.name = "Mix.002"
        mix_002_1.blend_type = 'MIX'
        mix_002_1.clamp_factor = True
        mix_002_1.clamp_result = False
        mix_002_1.data_type = 'RGBA'
        mix_002_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_002_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_002_1.inputs[2].default_value = 0.0
        #B_Float
        mix_002_1.inputs[3].default_value = 0.0
        #A_Vector
        mix_002_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_002_1.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Mix
        mix_3 = nodegroup_461.nodes.new("ShaderNodeMix")
        mix_3.name = "Mix"
        mix_3.blend_type = 'MIX'
        mix_3.clamp_factor = True
        mix_3.clamp_result = False
        mix_3.data_type = 'RGBA'
        mix_3.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_3.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_3.inputs[2].default_value = 0.0
        #B_Float
        mix_3.inputs[3].default_value = 0.0
        #A_Vector
        mix_3.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_3.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Math.007
        math_007_3 = nodegroup_461.nodes.new("ShaderNodeMath")
        math_007_3.name = "Math.007"
        math_007_3.operation = 'SQRT'
        math_007_3.use_clamp = False
        #Value_001
        math_007_3.inputs[1].default_value = 0.5
        #Value_002
        math_007_3.inputs[2].default_value = 0.5

        #node Group Input
        group_input_10 = nodegroup_461.nodes.new("NodeGroupInput")
        group_input_10.name = "Group Input"
        #nodegroup_461 inputs
        #input Input gloss
        compat.new_group_socket(nodegroup_461, 'INPUT', 'NodeSocketFloat', "Input gloss", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Select formula
        compat.new_group_socket(nodegroup_461, 'INPUT', 'NodeSocketFloat', "Select formula", default_value=1.0, min_value=1.0, max_value=3.0, attribute_domain='POINT')

        #input Enable sqrt-rough
        compat.new_group_socket(nodegroup_461, 'INPUT', 'NodeSocketFloat', "Enable sqrt-rough", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')




        #Set locations
        group_output_10.location = (1115.9761962890625, -1.7125484943389893)
        math_003_4.location = (-567.7554931640625, -107.86868286132812)
        math_006_4.location = (-564.3074340820312, -277.23492431640625)
        math_004_4.location = (-351.2453918457031, -102.07046508789062)
        math_002_4.location = (-349.7333679199219, 82.97952270507812)
        invert_color_1.location = (-353.52630615234375, -286.6778564453125)
        colorramp_2.location = (-343.40435791015625, -423.84954833984375)
        map_range_2.location = (-562.1928100585938, -455.3700256347656)
        math_2.location = (-567.9177856445312, 87.2588882446289)
        math_001_3.location = (-762.685791015625, 85.2015380859375)
        mix_003_2.location = (820.3511352539062, 283.0004577636719)
        separate_color_3.location = (-33.05149459838867, -337.7110595703125)
        mix_002_1.location = (397.95098876953125, 3.8021163940429688)
        mix_3.location = (178.3066864013672, 69.44408416748047)
        math_007_3.location = (625.1315307617188, -23.573150634765625)
        group_input_10.location = (-1486.973388671875, 192.1514129638672)

        #Set dimensions
        group_output_10.width, group_output_10.height = 140.0, 100.0
        math_003_4.width, math_003_4.height = 140.0, 100.0
        math_006_4.width, math_006_4.height = 140.0, 100.0
        math_004_4.width, math_004_4.height = 140.0, 100.0
        math_002_4.width, math_002_4.height = 140.0, 100.0
        invert_color_1.width, invert_color_1.height = 140.0, 100.0
        colorramp_2.width, colorramp_2.height = 240.0, 100.0
        map_range_2.width, map_range_2.height = 140.0, 100.0
        math_2.width, math_2.height = 140.0, 100.0
        math_001_3.width, math_001_3.height = 140.0, 100.0
        mix_003_2.width, mix_003_2.height = 140.0, 100.0
        separate_color_3.width, separate_color_3.height = 140.0, 100.0
        mix_002_1.width, mix_002_1.height = 140.0, 100.0
        mix_3.width, mix_3.height = 140.0, 100.0
        math_007_3.width, math_007_3.height = 140.0, 100.0
        group_input_10.width, group_input_10.height = 140.0, 100.0

        #initialize nodegroup_461 links
        #math_003_4.Value -> math_004_4.Value
        nodegroup_461.links.new(math_003_4.outputs[0], math_004_4.inputs[0])
        #math_2.Value -> math_002_4.Value
        nodegroup_461.links.new(math_2.outputs[0], math_002_4.inputs[0])
        #math_001_3.Value -> math_2.Value
        nodegroup_461.links.new(math_001_3.outputs[0], math_2.inputs[1])
        #group_input_10.Input gloss -> math_001_3.Value
        nodegroup_461.links.new(group_input_10.outputs[0], math_001_3.inputs[0])
        #group_input_10.Input gloss -> math_003_4.Value
        nodegroup_461.links.new(group_input_10.outputs[0], math_003_4.inputs[1])
        #group_input_10.Input gloss -> math_006_4.Value
        nodegroup_461.links.new(group_input_10.outputs[0], math_006_4.inputs[0])
        #math_006_4.Value -> invert_color_1.Color
        nodegroup_461.links.new(math_006_4.outputs[0], invert_color_1.inputs[1])
        #group_input_10.Select formula -> map_range_2.Value
        nodegroup_461.links.new(group_input_10.outputs[1], map_range_2.inputs[0])
        #map_range_2.Result -> colorramp_2.Fac
        nodegroup_461.links.new(map_range_2.outputs[0], colorramp_2.inputs[0])
        #colorramp_2.Color -> separate_color_3.Color
        nodegroup_461.links.new(colorramp_2.outputs[0], separate_color_3.inputs[0])
        #math_002_4.Value -> mix_3.A
        nodegroup_461.links.new(math_002_4.outputs[0], mix_3.inputs[6])
        #math_004_4.Value -> mix_3.B
        nodegroup_461.links.new(math_004_4.outputs[0], mix_3.inputs[7])
        #mix_3.Result -> mix_002_1.A
        nodegroup_461.links.new(mix_3.outputs[2], mix_002_1.inputs[6])
        #invert_color_1.Color -> mix_002_1.B
        nodegroup_461.links.new(invert_color_1.outputs[0], mix_002_1.inputs[7])
        #separate_color_3.Blue -> mix_002_1.Factor
        nodegroup_461.links.new(separate_color_3.outputs[2], mix_002_1.inputs[0])
        #separate_color_3.Green -> mix_3.Factor
        nodegroup_461.links.new(separate_color_3.outputs[1], mix_3.inputs[0])
        #mix_003_2.Result -> group_output_10.Roughness
        nodegroup_461.links.new(mix_003_2.outputs[2], group_output_10.inputs[0])
        #mix_002_1.Result -> mix_003_2.A
        nodegroup_461.links.new(mix_002_1.outputs[2], mix_003_2.inputs[6])
        #mix_002_1.Result -> math_007_3.Value
        nodegroup_461.links.new(mix_002_1.outputs[2], math_007_3.inputs[0])
        #math_007_3.Value -> mix_003_2.B
        nodegroup_461.links.new(math_007_3.outputs[0], mix_003_2.inputs[7])
        #group_input_10.Enable sqrt-rough -> mix_003_2.Factor
        nodegroup_461.links.new(group_input_10.outputs[2], mix_003_2.inputs[0])
        return nodegroup_461

    nodegroup_461 = nodegroup_461_node_group()

    #initialize NodeGroup.462 node group
    def nodegroup_462_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.462")
        if existing is not None:
            return existing
        nodegroup_462 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.462")

        #initialize nodegroup_462 nodes
        #node Group Output
        group_output_11 = nodegroup_462.nodes.new("NodeGroupOutput")
        group_output_11.name = "Group Output"
        group_output_11.is_active_output = True
        #nodegroup_462 outputs
        #output Roughness
        compat.new_group_socket(nodegroup_462, 'OUTPUT', 'NodeSocketFloat', "Roughness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Gloss for wet
        compat.new_group_socket(nodegroup_462, 'OUTPUT', 'NodeSocketFloat', "Gloss for wet", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group Input
        group_input_11 = nodegroup_462.nodes.new("NodeGroupInput")
        group_input_11.name = "Group Input"
        #nodegroup_462 inputs
        #input Input gloss base
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloat', "Input gloss base", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Input gloss from det bump
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloat', "Input gloss from det bump", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Use detail
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloatFactor', "Use detail", default_value=0.5, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Input gloss from det
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloat', "Input gloss from det", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Use detail bump
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloatFactor', "Use detail bump", default_value=0.5, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Select formula
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloat', "Select formula", default_value=1.0, min_value=1.0, max_value=3.0, attribute_domain='POINT')

        #input Enable sqrt-rough
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloat', "Enable sqrt-rough", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Smoothess add base
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloatFactor', "Smoothess add base", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Select formula
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloat', "Select formula", default_value=1.0, min_value=1.0, max_value=3.0, attribute_domain='POINT')

        #input Enable sqrt-rough
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloat', "Enable sqrt-rough", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Smoothness add detail
        compat.new_group_socket(nodegroup_462, 'INPUT', 'NodeSocketFloatFactor', "Smoothness add detail", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')



        #node Reroute
        reroute_3 = nodegroup_462.nodes.new("NodeReroute")
        reroute_3.name = "Reroute"
        #node Reroute.001
        reroute_001_3 = nodegroup_462.nodes.new("NodeReroute")
        reroute_001_3.name = "Reroute.001"
        #node Math.004
        math_004_5 = nodegroup_462.nodes.new("ShaderNodeMath")
        math_004_5.name = "Math.004"
        math_004_5.hide = True
        math_004_5.operation = 'MULTIPLY'
        math_004_5.use_clamp = False
        #Value_002
        math_004_5.inputs[2].default_value = 0.5

        #node Math.005
        math_005_3 = nodegroup_462.nodes.new("ShaderNodeMath")
        math_005_3.name = "Math.005"
        math_005_3.hide = True
        math_005_3.operation = 'MULTIPLY'
        math_005_3.use_clamp = False
        #Value_001
        math_005_3.inputs[1].default_value = 2.0
        #Value_002
        math_005_3.inputs[2].default_value = 0.5

        #node Mix.010
        mix_010 = nodegroup_462.nodes.new("ShaderNodeMix")
        mix_010.name = "Mix.010"
        mix_010.hide = True
        mix_010.blend_type = 'MIX'
        mix_010.clamp_factor = True
        mix_010.clamp_result = False
        mix_010.data_type = 'FLOAT'
        mix_010.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_010.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_010.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_010.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Mix.007
        mix_007 = nodegroup_462.nodes.new("ShaderNodeMix")
        mix_007.name = "Mix.007"
        mix_007.hide = True
        mix_007.blend_type = 'MIX'
        mix_007.clamp_factor = False
        mix_007.clamp_result = False
        mix_007.data_type = 'FLOAT'
        mix_007.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_007.inputs[1].default_value = (0.5, 0.5, 0.5)
        #B_Float
        mix_007.inputs[3].default_value = 0.0
        #A_Vector
        mix_007.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_007.inputs[5].default_value = (0.0, 0.0, 0.0)
        #B_Color
        mix_007.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Group.007
        group_007 = nodegroup_462.nodes.new("ShaderNodeGroup")
        group_007.label = "Select formula for Gloss to Rough det"
        group_007.name = "Group.007"
        group_007.hide = True
        group_007.node_tree = nodegroup_460

        #node Mix
        mix_4 = nodegroup_462.nodes.new("ShaderNodeMix")
        mix_4.name = "Mix"
        mix_4.hide = True
        mix_4.blend_type = 'MIX'
        mix_4.clamp_factor = True
        mix_4.clamp_result = False
        mix_4.data_type = 'FLOAT'
        mix_4.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_4.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_4.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_4.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Group.003
        group_003 = nodegroup_462.nodes.new("ShaderNodeGroup")
        group_003.label = "Select formula for Gloss to Rough"
        group_003.name = "Group.003"
        group_003.hide = True
        group_003.node_tree = nodegroup_461

        #node Mix.001
        mix_001 = nodegroup_462.nodes.new("ShaderNodeMix")
        mix_001.name = "Mix.001"
        mix_001.hide = True
        mix_001.blend_type = 'MIX'
        mix_001.clamp_factor = False
        mix_001.clamp_result = False
        mix_001.data_type = 'FLOAT'
        mix_001.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_001.inputs[1].default_value = (0.5, 0.5, 0.5)
        #B_Float
        mix_001.inputs[3].default_value = 0.0
        #A_Vector
        mix_001.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_001.inputs[5].default_value = (0.0, 0.0, 0.0)
        #B_Color
        mix_001.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.009
        mix_009 = nodegroup_462.nodes.new("ShaderNodeMix")
        mix_009.name = "Mix.009"
        mix_009.hide = True
        mix_009.blend_type = 'MIX'
        mix_009.clamp_factor = True
        mix_009.clamp_result = False
        mix_009.data_type = 'FLOAT'
        mix_009.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_009.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_009.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_009.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Math.002
        math_002_5 = nodegroup_462.nodes.new("ShaderNodeMath")
        math_002_5.name = "Math.002"
        math_002_5.hide = True
        math_002_5.operation = 'MULTIPLY'
        math_002_5.use_clamp = False
        #Value_001
        math_002_5.inputs[1].default_value = 2.0
        #Value_002
        math_002_5.inputs[2].default_value = 0.5

        #node Math.001
        math_001_4 = nodegroup_462.nodes.new("ShaderNodeMath")
        math_001_4.name = "Math.001"
        math_001_4.hide = True
        math_001_4.operation = 'MULTIPLY'
        math_001_4.use_clamp = False
        #Value_002
        math_001_4.inputs[2].default_value = 0.5


        #Set locations
        group_output_11.location = (1455.1776123046875, 369.9606628417969)
        group_input_11.location = (-1174.732666015625, 108.67879486083984)
        reroute_3.location = (700.0, -80.0)
        reroute_001_3.location = (700.0, -120.0)
        math_004_5.location = (760.0, -180.0)
        math_005_3.location = (940.0, -180.0)
        mix_010.location = (1180.0, -60.0)
        mix_007.location = (80.0, -140.0)
        group_007.location = (-520.0, -160.0)
        mix_4.location = (-740.0, -100.0)
        group_003.location = (-320.0, 60.0)
        mix_001.location = (60.0, 160.0)
        mix_009.location = (920.0, 360.0)
        math_002_5.location = (580.0, 200.0)
        math_001_4.location = (340.0, 120.0)

        #Set dimensions
        group_output_11.width, group_output_11.height = 140.0, 100.0
        group_input_11.width, group_input_11.height = 140.0, 100.0
        reroute_3.width, reroute_3.height = 16.0, 100.0
        reroute_001_3.width, reroute_001_3.height = 16.0, 100.0
        math_004_5.width, math_004_5.height = 140.0, 100.0
        math_005_3.width, math_005_3.height = 140.0, 100.0
        mix_010.width, mix_010.height = 140.0, 100.0
        mix_007.width, mix_007.height = 140.0, 100.0
        group_007.width, group_007.height = 243.032958984375, 100.0
        mix_4.width, mix_4.height = 140.0, 100.0
        group_003.width, group_003.height = 243.032958984375, 100.0
        mix_001.width, mix_001.height = 140.0, 100.0
        mix_009.width, mix_009.height = 140.0, 100.0
        math_002_5.width, math_002_5.height = 140.0, 100.0
        math_001_4.width, math_001_4.height = 140.0, 100.0

        #initialize nodegroup_462 links
        #math_001_4.Value -> math_002_5.Value
        nodegroup_462.links.new(math_001_4.outputs[0], math_002_5.inputs[0])
        #group_003.Roughness -> mix_001.A
        nodegroup_462.links.new(group_003.outputs[0], mix_001.inputs[6])
        #group_007.Roughness -> mix_007.A
        nodegroup_462.links.new(group_007.outputs[0], mix_007.inputs[6])
        #group_input_11.Input gloss base -> group_003.Input gloss
        nodegroup_462.links.new(group_input_11.outputs[0], group_003.inputs[0])
        #group_input_11.Select formula -> group_007.Select formula
        nodegroup_462.links.new(group_input_11.outputs[8], group_007.inputs[1])
        #group_input_11.Smoothness add detail -> mix_007.Factor
        nodegroup_462.links.new(group_input_11.outputs[10], mix_007.inputs[0])
        #group_input_11.Smoothess add base -> mix_001.Factor
        nodegroup_462.links.new(group_input_11.outputs[7], mix_001.inputs[0])
        #group_input_11.Enable sqrt-rough -> group_003.Enable sqrt-rough
        nodegroup_462.links.new(group_input_11.outputs[6], group_003.inputs[2])
        #group_input_11.Select formula -> group_003.Select formula
        nodegroup_462.links.new(group_input_11.outputs[5], group_003.inputs[1])
        #group_input_11.Enable sqrt-rough -> group_007.Enable sqrt-rough
        nodegroup_462.links.new(group_input_11.outputs[9], group_007.inputs[2])
        #group_input_11.Use detail -> mix_009.Factor
        nodegroup_462.links.new(group_input_11.outputs[2], mix_009.inputs[0])
        #group_input_11.Use detail bump -> mix_4.Factor
        nodegroup_462.links.new(group_input_11.outputs[4], mix_4.inputs[0])
        #group_input_11.Input gloss from det -> mix_4.A
        nodegroup_462.links.new(group_input_11.outputs[3], mix_4.inputs[6])
        #group_input_11.Input gloss from det bump -> mix_4.B
        nodegroup_462.links.new(group_input_11.outputs[1], mix_4.inputs[7])
        #math_002_5.Value -> mix_009.B
        nodegroup_462.links.new(math_002_5.outputs[0], mix_009.inputs[7])
        #group_input_11.Input gloss base -> reroute_3.Input
        nodegroup_462.links.new(group_input_11.outputs[0], reroute_3.inputs[0])
        #group_input_11.Use detail -> mix_010.Factor
        nodegroup_462.links.new(group_input_11.outputs[2], mix_010.inputs[0])
        #reroute_3.Output -> mix_010.A
        nodegroup_462.links.new(reroute_3.outputs[0], mix_010.inputs[6])
        #reroute_3.Output -> math_004_5.Value
        nodegroup_462.links.new(reroute_3.outputs[0], math_004_5.inputs[0])
        #reroute_001_3.Output -> math_004_5.Value
        nodegroup_462.links.new(reroute_001_3.outputs[0], math_004_5.inputs[1])
        #math_004_5.Value -> math_005_3.Value
        nodegroup_462.links.new(math_004_5.outputs[0], math_005_3.inputs[0])
        #math_005_3.Value -> mix_010.B
        nodegroup_462.links.new(math_005_3.outputs[0], mix_010.inputs[7])
        #mix_4.Result -> reroute_001_3.Input
        nodegroup_462.links.new(mix_4.outputs[0], reroute_001_3.inputs[0])
        #mix_4.Result -> group_007.Input gloss
        nodegroup_462.links.new(mix_4.outputs[0], group_007.inputs[0])
        #group_input_11.Input gloss from det -> mix_4.A
        nodegroup_462.links.new(group_input_11.outputs[3], mix_4.inputs[2])
        #group_input_11.Input gloss from det bump -> mix_4.B
        nodegroup_462.links.new(group_input_11.outputs[1], mix_4.inputs[3])
        #group_007.Roughness -> mix_007.A
        nodegroup_462.links.new(group_007.outputs[0], mix_007.inputs[2])
        #mix_001.Result -> math_001_4.Value
        nodegroup_462.links.new(mix_001.outputs[0], math_001_4.inputs[0])
        #mix_001.Result -> mix_009.A
        nodegroup_462.links.new(mix_001.outputs[0], mix_009.inputs[6])
        #group_003.Roughness -> mix_001.A
        nodegroup_462.links.new(group_003.outputs[0], mix_001.inputs[2])
        #mix_007.Result -> math_001_4.Value
        nodegroup_462.links.new(mix_007.outputs[0], math_001_4.inputs[1])
        #reroute_3.Output -> mix_010.A
        nodegroup_462.links.new(reroute_3.outputs[0], mix_010.inputs[2])
        #math_005_3.Value -> mix_010.B
        nodegroup_462.links.new(math_005_3.outputs[0], mix_010.inputs[3])
        #mix_010.Result -> group_output_11.Gloss for wet
        nodegroup_462.links.new(mix_010.outputs[0], group_output_11.inputs[1])
        #math_002_5.Value -> mix_009.B
        nodegroup_462.links.new(math_002_5.outputs[0], mix_009.inputs[3])
        #mix_001.Result -> mix_009.A
        nodegroup_462.links.new(mix_001.outputs[0], mix_009.inputs[2])
        #mix_009.Result -> group_output_11.Roughness
        nodegroup_462.links.new(mix_009.outputs[0], group_output_11.inputs[0])
        return nodegroup_462

    nodegroup_462 = nodegroup_462_node_group()

    #initialize NodeGroup.467 node group
    def nodegroup_467_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.467")
        if existing is not None:
            return existing
        nodegroup_467 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.467")

        #initialize nodegroup_467 nodes
        #node Frame
        frame_1 = nodegroup_467.nodes.new("NodeFrame")
        frame_1.label = "SubSurface Shading"
        frame_1.name = "Frame"
        frame_1.label_size = 64
        frame_1.shrink = True

        #node Reroute.010
        reroute_010_1 = nodegroup_467.nodes.new("NodeReroute")
        reroute_010_1.name = "Reroute.010"
        #node Reroute.011
        reroute_011_1 = nodegroup_467.nodes.new("NodeReroute")
        reroute_011_1.name = "Reroute.011"
        #node Reroute.012
        reroute_012_1 = nodegroup_467.nodes.new("NodeReroute")
        reroute_012_1.name = "Reroute.012"
        #node Add Shader.003
        add_shader_003_1 = nodegroup_467.nodes.new("ShaderNodeAddShader")
        add_shader_003_1.name = "Add Shader.003"

        #node Mix Shader.002
        mix_shader_002_2 = nodegroup_467.nodes.new("ShaderNodeMixShader")
        mix_shader_002_2.name = "Mix Shader.002"

        #node Mix Shader.003
        mix_shader_003_1 = nodegroup_467.nodes.new("ShaderNodeMixShader")
        mix_shader_003_1.name = "Mix Shader.003"

        #node Mix Shader.004
        mix_shader_004_1 = nodegroup_467.nodes.new("ShaderNodeMixShader")
        mix_shader_004_1.name = "Mix Shader.004"

        #node Add Shader.004
        add_shader_004_1 = nodegroup_467.nodes.new("ShaderNodeAddShader")
        add_shader_004_1.name = "Add Shader.004"

        #node Add Shader.005
        add_shader_005_1 = nodegroup_467.nodes.new("ShaderNodeAddShader")
        add_shader_005_1.name = "Add Shader.005"

        #node Reroute.002
        reroute_002_2 = nodegroup_467.nodes.new("NodeReroute")
        reroute_002_2.name = "Reroute.002"
        #node Reroute.003
        reroute_003_1 = nodegroup_467.nodes.new("NodeReroute")
        reroute_003_1.name = "Reroute.003"
        #node Reroute.006
        reroute_006_1 = nodegroup_467.nodes.new("NodeReroute")
        reroute_006_1.name = "Reroute.006"
        #node Reroute.007
        reroute_007_1 = nodegroup_467.nodes.new("NodeReroute")
        reroute_007_1.name = "Reroute.007"
        #node Reroute.008
        reroute_008_1 = nodegroup_467.nodes.new("NodeReroute")
        reroute_008_1.name = "Reroute.008"
        #node Add Shader.001
        add_shader_001_1 = nodegroup_467.nodes.new("ShaderNodeAddShader")
        add_shader_001_1.name = "Add Shader.001"

        #node Add Shader.002
        add_shader_002_1 = nodegroup_467.nodes.new("ShaderNodeAddShader")
        add_shader_002_1.name = "Add Shader.002"

        #node Subsurface Scattering.003
        subsurface_scattering_003_1 = nodegroup_467.nodes.new("ShaderNodeSubsurfaceScattering")
        subsurface_scattering_003_1.name = "Subsurface Scattering.003"
        compat.set_sss_falloff(subsurface_scattering_003_1, 'RANDOM_WALK')
        #Radius
        if 'Radius' in subsurface_scattering_003_1.inputs: subsurface_scattering_003_1.inputs['Radius'].default_value = (1.0, 0.20000000298023224, 0.10000000149011612)
        #Anisotropy
        if 'Anisotropy' in subsurface_scattering_003_1.inputs: subsurface_scattering_003_1.inputs['Anisotropy'].default_value = 0.0
        #Weight

        #node Subsurface Scattering.002
        subsurface_scattering_002_1 = nodegroup_467.nodes.new("ShaderNodeSubsurfaceScattering")
        subsurface_scattering_002_1.name = "Subsurface Scattering.002"
        compat.set_sss_falloff(subsurface_scattering_002_1, 'RANDOM_WALK_FIXED_RADIUS')
        #Radius
        if 'Radius' in subsurface_scattering_002_1.inputs: subsurface_scattering_002_1.inputs['Radius'].default_value = (1.0, 0.20000000298023224, 0.10000000149011612)
        #Anisotropy
        if 'Anisotropy' in subsurface_scattering_002_1.inputs: subsurface_scattering_002_1.inputs['Anisotropy'].default_value = 0.0
        #Weight

        #node Subsurface Scattering.001
        subsurface_scattering_001_1 = nodegroup_467.nodes.new("ShaderNodeSubsurfaceScattering")
        subsurface_scattering_001_1.name = "Subsurface Scattering.001"
        compat.set_sss_falloff(subsurface_scattering_001_1, 'BURLEY')
        #Radius
        if 'Radius' in subsurface_scattering_001_1.inputs: subsurface_scattering_001_1.inputs['Radius'].default_value = (1.0, 0.20000000298023224, 0.10000000149011612)
        #IOR
        if 'IOR' in subsurface_scattering_001_1.inputs: subsurface_scattering_001_1.inputs['IOR'].default_value = 1.399999976158142
        #Anisotropy
        if 'Anisotropy' in subsurface_scattering_001_1.inputs: subsurface_scattering_001_1.inputs['Anisotropy'].default_value = 0.0
        #Weight

        #node Group Output
        group_output_12 = nodegroup_467.nodes.new("NodeGroupOutput")
        group_output_12.name = "Group Output"
        group_output_12.is_active_output = True
        #nodegroup_467 outputs
        #output Combined Shader
        compat.new_group_socket(nodegroup_467, 'OUTPUT', 'NodeSocketShader', "Combined Shader", attribute_domain='POINT')



        #node Separate Color
        separate_color_4 = nodegroup_467.nodes.new("ShaderNodeSeparateColor")
        separate_color_4.name = "Separate Color"
        separate_color_4.hide = True
        separate_color_4.mode = 'RGB'

        #node Map Range
        map_range_3 = nodegroup_467.nodes.new("ShaderNodeMapRange")
        map_range_3.name = "Map Range"
        map_range_3.hide = True
        map_range_3.clamp = False
        map_range_3.data_type = 'FLOAT'
        map_range_3.interpolation_type = 'SMOOTHSTEP'
        #From Min
        map_range_3.inputs[1].default_value = 1.0
        #From Max
        map_range_3.inputs[2].default_value = 3.0
        #To Min
        map_range_3.inputs[3].default_value = 0.0
        #To Max
        map_range_3.inputs[4].default_value = 1.0
        #Steps
        map_range_3.inputs[5].default_value = 4.0
        #Vector
        map_range_3.inputs[6].default_value = (0.0, 0.0, 0.0)
        #From_Min_FLOAT3
        map_range_3.inputs[7].default_value = (0.0, 0.0, 0.0)
        #From_Max_FLOAT3
        map_range_3.inputs[8].default_value = (1.0, 1.0, 1.0)
        #To_Min_FLOAT3
        map_range_3.inputs[9].default_value = (0.0, 0.0, 0.0)
        #To_Max_FLOAT3
        map_range_3.inputs[10].default_value = (1.0, 1.0, 1.0)
        #Steps_FLOAT3
        map_range_3.inputs[11].default_value = (4.0, 4.0, 4.0)

        #node ColorRamp
        colorramp_3 = nodegroup_467.nodes.new("ShaderNodeValToRGB")
        colorramp_3.name = "ColorRamp"
        colorramp_3.hide = True
        colorramp_3.color_ramp.color_mode = 'RGB'
        colorramp_3.color_ramp.hue_interpolation = 'NEAR'
        colorramp_3.color_ramp.interpolation = 'LINEAR'

        #initialize color ramp elements
        colorramp_3.color_ramp.elements.remove(colorramp_3.color_ramp.elements[0])
        colorramp_3_cre_0 = colorramp_3.color_ramp.elements[0]
        colorramp_3_cre_0.position = 0.0
        colorramp_3_cre_0.alpha = 1.0
        colorramp_3_cre_0.color = (1.0, 0.0, 0.0, 1.0)

        colorramp_3_cre_1 = colorramp_3.color_ramp.elements.new(0.5)
        colorramp_3_cre_1.alpha = 1.0
        colorramp_3_cre_1.color = (0.0, 1.0, 0.0, 1.0)

        colorramp_3_cre_2 = colorramp_3.color_ramp.elements.new(1.0)
        colorramp_3_cre_2.alpha = 1.0
        colorramp_3_cre_2.color = (0.0, 0.0, 1.0, 1.0)


        #node Group Input
        group_input_12 = nodegroup_467.nodes.new("NodeGroupInput")
        group_input_12.name = "Group Input"
        #nodegroup_467 inputs
        #input Mixer with Shader
        compat.new_group_socket(nodegroup_467, 'INPUT', 'NodeSocketShader', "Mixer with Shader", attribute_domain='POINT')

        #input Diffuse for SSS
        compat.new_group_socket(nodegroup_467, 'INPUT', 'NodeSocketColor', "Diffuse for SSS", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input Normal Map
        compat.new_group_socket(nodegroup_467, 'INPUT', 'NodeSocketVector', "Normal Map", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Selector
        compat.new_group_socket(nodegroup_467, 'INPUT', 'NodeSocketFloat', "Selector", default_value=1.0, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Scale SSS
        compat.new_group_socket(nodegroup_467, 'INPUT', 'NodeSocketFloat', "Scale SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input IOR SSS
        compat.new_group_socket(nodegroup_467, 'INPUT', 'NodeSocketFloat', "IOR SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #Set parents
        reroute_010_1.parent = frame_1
        reroute_011_1.parent = frame_1
        reroute_012_1.parent = frame_1
        add_shader_003_1.parent = frame_1
        mix_shader_002_2.parent = frame_1
        mix_shader_003_1.parent = frame_1
        mix_shader_004_1.parent = frame_1
        add_shader_004_1.parent = frame_1
        add_shader_005_1.parent = frame_1
        reroute_002_2.parent = frame_1
        reroute_003_1.parent = frame_1
        reroute_006_1.parent = frame_1
        reroute_007_1.parent = frame_1
        reroute_008_1.parent = frame_1
        add_shader_001_1.parent = frame_1
        add_shader_002_1.parent = frame_1
        subsurface_scattering_003_1.parent = frame_1
        subsurface_scattering_002_1.parent = frame_1
        subsurface_scattering_001_1.parent = frame_1
        separate_color_4.parent = frame_1
        map_range_3.parent = frame_1
        colorramp_3.parent = frame_1

        #Set locations
        frame_1.location = (-737.4614868164062, 833.7937622070312)
        reroute_010_1.location = (-705.9049072265625, -1044.2874755859375)
        reroute_011_1.location = (-759.592041015625, -1103.883544921875)
        reroute_012_1.location = (-859.4810791015625, -1175.9246826171875)
        add_shader_003_1.location = (1704.118896484375, -852.39892578125)
        mix_shader_002_2.location = (1898.15771484375, -579.1281127929688)
        mix_shader_003_1.location = (1926.1990966796875, -758.1737060546875)
        mix_shader_004_1.location = (2046.080322265625, -950.6649169921875)
        add_shader_004_1.location = (2153.149169921875, -489.13946533203125)
        add_shader_005_1.location = (2372.404052734375, -423.1900329589844)
        reroute_002_2.location = (747.4803466796875, -1198.8944091796875)
        reroute_003_1.location = (519.2964477539062, -1100.5322265625)
        reroute_006_1.location = (334.72454833984375, -1026.6292724609375)
        reroute_007_1.location = (564.2297973632812, -1260.1158447265625)
        reroute_008_1.location = (-763.0267333984375, -1286.922607421875)
        add_shader_001_1.location = (1649.4248046875, -524.2224731445312)
        add_shader_002_1.location = (1680.186279296875, -690.416015625)
        subsurface_scattering_003_1.location = (1513.458251953125, -1339.27294921875)
        subsurface_scattering_002_1.location = (1371.946533203125, -1074.5908203125)
        subsurface_scattering_001_1.location = (1164.7930908203125, -952.69921875)
        group_output_12.location = (1855.053466796875, 0.0)
        separate_color_4.location = (299.7208251953125, -940.9454345703125)
        map_range_3.location = (-374.67327880859375, -949.409423828125)
        colorramp_3.location = (-87.89971923828125, -948.7904052734375)
        group_input_12.location = (-1834.942626953125, 0.0)

        #Set dimensions
        frame_1.width, frame_1.height = 3439.942626953125, 1258.0
        reroute_010_1.width, reroute_010_1.height = 100.0, 100.0
        reroute_011_1.width, reroute_011_1.height = 100.0, 100.0
        reroute_012_1.width, reroute_012_1.height = 100.0, 100.0
        add_shader_003_1.width, add_shader_003_1.height = 140.0, 100.0
        mix_shader_002_2.width, mix_shader_002_2.height = 140.0, 100.0
        mix_shader_003_1.width, mix_shader_003_1.height = 140.0, 100.0
        mix_shader_004_1.width, mix_shader_004_1.height = 140.0, 100.0
        add_shader_004_1.width, add_shader_004_1.height = 140.0, 100.0
        add_shader_005_1.width, add_shader_005_1.height = 140.0, 100.0
        reroute_002_2.width, reroute_002_2.height = 100.0, 100.0
        reroute_003_1.width, reroute_003_1.height = 100.0, 100.0
        reroute_006_1.width, reroute_006_1.height = 100.0, 100.0
        reroute_007_1.width, reroute_007_1.height = 100.0, 100.0
        reroute_008_1.width, reroute_008_1.height = 100.0, 100.0
        add_shader_001_1.width, add_shader_001_1.height = 140.0, 100.0
        add_shader_002_1.width, add_shader_002_1.height = 140.0, 100.0
        subsurface_scattering_003_1.width, subsurface_scattering_003_1.height = 150.0, 100.0
        subsurface_scattering_002_1.width, subsurface_scattering_002_1.height = 150.0, 100.0
        subsurface_scattering_001_1.width, subsurface_scattering_001_1.height = 150.0, 100.0
        group_output_12.width, group_output_12.height = 140.0, 100.0
        separate_color_4.width, separate_color_4.height = 140.0, 100.0
        map_range_3.width, map_range_3.height = 140.0, 100.0
        colorramp_3.width, colorramp_3.height = 240.0, 100.0
        group_input_12.width, group_input_12.height = 140.0, 100.0

        #initialize nodegroup_467 links
        #reroute_003_1.Output -> subsurface_scattering_002_1.Scale
        nodegroup_467.links.new(reroute_003_1.outputs[0], subsurface_scattering_002_1.inputs['Scale'])
        #subsurface_scattering_001_1.BSSRDF -> add_shader_001_1.Shader
        nodegroup_467.links.new(subsurface_scattering_001_1.outputs[0], add_shader_001_1.inputs[1])
        #subsurface_scattering_002_1.BSSRDF -> add_shader_002_1.Shader
        nodegroup_467.links.new(subsurface_scattering_002_1.outputs[0], add_shader_002_1.inputs[1])
        #reroute_003_1.Output -> subsurface_scattering_003_1.Scale
        nodegroup_467.links.new(reroute_003_1.outputs[0], subsurface_scattering_003_1.inputs['Scale'])
        #reroute_011_1.Output -> reroute_003_1.Input
        nodegroup_467.links.new(reroute_011_1.outputs[0], reroute_003_1.inputs[0])
        #reroute_006_1.Output -> subsurface_scattering_001_1.Color
        nodegroup_467.links.new(reroute_006_1.outputs[0], subsurface_scattering_001_1.inputs['Color'])
        #mix_shader_004_1.Shader -> add_shader_005_1.Shader
        nodegroup_467.links.new(mix_shader_004_1.outputs[0], add_shader_005_1.inputs[1])
        #reroute_007_1.Output -> subsurface_scattering_002_1.IOR
        nodegroup_467.links.new(reroute_007_1.outputs[0], subsurface_scattering_002_1.inputs['IOR'])
        #reroute_012_1.Output -> reroute_002_2.Input
        nodegroup_467.links.new(reroute_012_1.outputs[0], reroute_002_2.inputs[0])
        #separate_color_4.Blue -> mix_shader_004_1.Fac
        nodegroup_467.links.new(separate_color_4.outputs[2], mix_shader_004_1.inputs[0])
        #reroute_006_1.Output -> subsurface_scattering_003_1.Color
        nodegroup_467.links.new(reroute_006_1.outputs[0], subsurface_scattering_003_1.inputs['Color'])
        #add_shader_001_1.Shader -> mix_shader_002_2.Shader
        nodegroup_467.links.new(add_shader_001_1.outputs[0], mix_shader_002_2.inputs[2])
        #separate_color_4.Green -> mix_shader_003_1.Fac
        nodegroup_467.links.new(separate_color_4.outputs[1], mix_shader_003_1.inputs[0])
        #reroute_007_1.Output -> subsurface_scattering_003_1.IOR
        nodegroup_467.links.new(reroute_007_1.outputs[0], subsurface_scattering_003_1.inputs['IOR'])
        #mix_shader_003_1.Shader -> add_shader_004_1.Shader
        nodegroup_467.links.new(mix_shader_003_1.outputs[0], add_shader_004_1.inputs[1])
        #add_shader_002_1.Shader -> mix_shader_003_1.Shader
        nodegroup_467.links.new(add_shader_002_1.outputs[0], mix_shader_003_1.inputs[2])
        #colorramp_3.Color -> separate_color_4.Color
        nodegroup_467.links.new(colorramp_3.outputs[0], separate_color_4.inputs[0])
        #reroute_002_2.Output -> subsurface_scattering_003_1.Normal
        nodegroup_467.links.new(reroute_002_2.outputs[0], subsurface_scattering_003_1.inputs['Normal'])
        #separate_color_4.Red -> mix_shader_002_2.Fac
        nodegroup_467.links.new(separate_color_4.outputs[0], mix_shader_002_2.inputs[0])
        #reroute_003_1.Output -> subsurface_scattering_001_1.Scale
        nodegroup_467.links.new(reroute_003_1.outputs[0], subsurface_scattering_001_1.inputs['Scale'])
        #map_range_3.Result -> colorramp_3.Fac
        nodegroup_467.links.new(map_range_3.outputs[0], colorramp_3.inputs[0])
        #subsurface_scattering_003_1.BSSRDF -> add_shader_003_1.Shader
        nodegroup_467.links.new(subsurface_scattering_003_1.outputs[0], add_shader_003_1.inputs[1])
        #reroute_010_1.Output -> reroute_006_1.Input
        nodegroup_467.links.new(reroute_010_1.outputs[0], reroute_006_1.inputs[0])
        #add_shader_004_1.Shader -> add_shader_005_1.Shader
        nodegroup_467.links.new(add_shader_004_1.outputs[0], add_shader_005_1.inputs[0])
        #reroute_002_2.Output -> subsurface_scattering_002_1.Normal
        nodegroup_467.links.new(reroute_002_2.outputs[0], subsurface_scattering_002_1.inputs['Normal'])
        #reroute_006_1.Output -> subsurface_scattering_002_1.Color
        nodegroup_467.links.new(reroute_006_1.outputs[0], subsurface_scattering_002_1.inputs['Color'])
        #mix_shader_002_2.Shader -> add_shader_004_1.Shader
        nodegroup_467.links.new(mix_shader_002_2.outputs[0], add_shader_004_1.inputs[0])
        #add_shader_003_1.Shader -> mix_shader_004_1.Shader
        nodegroup_467.links.new(add_shader_003_1.outputs[0], mix_shader_004_1.inputs[2])
        #reroute_008_1.Output -> reroute_007_1.Input
        nodegroup_467.links.new(reroute_008_1.outputs[0], reroute_007_1.inputs[0])
        #reroute_002_2.Output -> subsurface_scattering_001_1.Normal
        nodegroup_467.links.new(reroute_002_2.outputs[0], subsurface_scattering_001_1.inputs['Normal'])
        #group_input_12.Diffuse for SSS -> reroute_010_1.Input
        nodegroup_467.links.new(group_input_12.outputs[1], reroute_010_1.inputs[0])
        #group_input_12.Scale SSS -> reroute_011_1.Input
        nodegroup_467.links.new(group_input_12.outputs[4], reroute_011_1.inputs[0])
        #group_input_12.IOR SSS -> reroute_008_1.Input
        nodegroup_467.links.new(group_input_12.outputs[5], reroute_008_1.inputs[0])
        #group_input_12.Mixer with Shader -> add_shader_003_1.Shader
        nodegroup_467.links.new(group_input_12.outputs[0], add_shader_003_1.inputs[0])
        #group_input_12.Mixer with Shader -> add_shader_001_1.Shader
        nodegroup_467.links.new(group_input_12.outputs[0], add_shader_001_1.inputs[0])
        #group_input_12.Mixer with Shader -> add_shader_002_1.Shader
        nodegroup_467.links.new(group_input_12.outputs[0], add_shader_002_1.inputs[0])
        #group_input_12.Selector -> map_range_3.Value
        nodegroup_467.links.new(group_input_12.outputs[3], map_range_3.inputs[0])
        #group_input_12.Normal Map -> reroute_012_1.Input
        nodegroup_467.links.new(group_input_12.outputs[2], reroute_012_1.inputs[0])
        #add_shader_005_1.Shader -> group_output_12.Combined Shader
        nodegroup_467.links.new(add_shader_005_1.outputs[0], group_output_12.inputs[0])
        return nodegroup_467

    nodegroup_467 = nodegroup_467_node_group()

    #initialize NodeGroup.468 node group
    def nodegroup_468_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.468")
        if existing is not None:
            return existing
        nodegroup_468 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.468")

        #initialize nodegroup_468 nodes
        #node Separate Color
        separate_color_5 = nodegroup_468.nodes.new("ShaderNodeSeparateColor")
        separate_color_5.name = "Separate Color"
        separate_color_5.mode = 'RGB'

        #node Math.002
        math_002_6 = nodegroup_468.nodes.new("ShaderNodeMath")
        math_002_6.name = "Math.002"
        math_002_6.operation = 'MULTIPLY'
        math_002_6.use_clamp = False
        #Value_002
        math_002_6.inputs[2].default_value = 0.5

        #node Group Input
        group_input_13 = nodegroup_468.nodes.new("NodeGroupInput")
        group_input_13.name = "Group Input"
        #nodegroup_468 inputs
        #input Diffuse
        compat.new_group_socket(nodegroup_468, 'INPUT', 'NodeSocketColor', "Diffuse", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input RGB Detail
        compat.new_group_socket(nodegroup_468, 'INPUT', 'NodeSocketColor', "RGB Detail", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Bright
        compat.new_group_socket(nodegroup_468, 'INPUT', 'NodeSocketFloat', "Bright", default_value=0.0, min_value=-100.0, max_value=100.0, attribute_domain='POINT')

        #input Contrast
        compat.new_group_socket(nodegroup_468, 'INPUT', 'NodeSocketFloat', "Contrast", default_value=0.0, min_value=-100.0, max_value=100.0, attribute_domain='POINT')



        #node Separate Color.001
        separate_color_001_3 = nodegroup_468.nodes.new("ShaderNodeSeparateColor")
        separate_color_001_3.name = "Separate Color.001"
        separate_color_001_3.mode = 'RGB'

        #node Math.003
        math_003_5 = nodegroup_468.nodes.new("ShaderNodeMath")
        math_003_5.name = "Math.003"
        math_003_5.operation = 'MULTIPLY'
        math_003_5.use_clamp = False
        #Value_002
        math_003_5.inputs[2].default_value = 0.5

        #node Group Output
        group_output_13 = nodegroup_468.nodes.new("NodeGroupOutput")
        group_output_13.name = "Group Output"
        group_output_13.is_active_output = True
        #nodegroup_468 outputs
        #output Combined texture
        compat.new_group_socket(nodegroup_468, 'OUTPUT', 'NodeSocketColor', "Combined texture", default_value=(0.0, 0.0, 0.0, 0.0), attribute_domain='POINT')



        #node Math.001
        math_001_5 = nodegroup_468.nodes.new("ShaderNodeMath")
        math_001_5.name = "Math.001"
        math_001_5.operation = 'MULTIPLY'
        math_001_5.use_clamp = False
        #Value_002
        math_001_5.inputs[2].default_value = 0.5

        #node Math.004
        math_004_6 = nodegroup_468.nodes.new("ShaderNodeMath")
        math_004_6.name = "Math.004"
        math_004_6.operation = 'MULTIPLY'
        math_004_6.use_clamp = False
        #Value_001
        math_004_6.inputs[1].default_value = 2.0
        #Value_002
        math_004_6.inputs[2].default_value = 0.5

        #node Math.005
        math_005_4 = nodegroup_468.nodes.new("ShaderNodeMath")
        math_005_4.name = "Math.005"
        math_005_4.operation = 'MULTIPLY'
        math_005_4.use_clamp = False
        #Value_001
        math_005_4.inputs[1].default_value = 2.0
        #Value_002
        math_005_4.inputs[2].default_value = 0.5

        #node Math.006
        math_006_5 = nodegroup_468.nodes.new("ShaderNodeMath")
        math_006_5.name = "Math.006"
        math_006_5.operation = 'MULTIPLY'
        math_006_5.use_clamp = False
        #Value_001
        math_006_5.inputs[1].default_value = 2.0
        #Value_002
        math_006_5.inputs[2].default_value = 0.5

        #node Combine Color.001
        combine_color_001_3 = nodegroup_468.nodes.new("ShaderNodeCombineColor")
        combine_color_001_3.name = "Combine Color.001"
        combine_color_001_3.mode = 'RGB'

        #node Brightness/Contrast
        brightness_contrast_2 = nodegroup_468.nodes.new("ShaderNodeBrightContrast")
        brightness_contrast_2.name = "Brightness/Contrast"


        #Set locations
        separate_color_5.location = (-483.2694091796875, 19.035415649414062)
        math_002_6.location = (-256.3536071777344, -26.9744873046875)
        group_input_13.location = (-1269.43017578125, -62.0616569519043)
        separate_color_001_3.location = (-484.036865234375, -151.96676635742188)
        math_003_5.location = (-253.174072265625, -200.1832275390625)
        group_output_13.location = (1107.168701171875, 38.49213409423828)
        math_001_5.location = (-259.6373596191406, 148.9635009765625)
        math_004_6.location = (-48.36486053466797, 151.82516479492188)
        math_005_4.location = (-49.441864013671875, -26.13968276977539)
        math_006_5.location = (-44.36567306518555, -197.33248901367188)
        combine_color_001_3.location = (407.6352233886719, 72.80400085449219)
        brightness_contrast_2.location = (-811.53271484375, -214.96224975585938)

        #Set dimensions
        separate_color_5.width, separate_color_5.height = 140.0, 100.0
        math_002_6.width, math_002_6.height = 140.0, 100.0
        group_input_13.width, group_input_13.height = 140.0, 100.0
        separate_color_001_3.width, separate_color_001_3.height = 140.0, 100.0
        math_003_5.width, math_003_5.height = 140.0, 100.0
        group_output_13.width, group_output_13.height = 140.0, 100.0
        math_001_5.width, math_001_5.height = 140.0, 100.0
        math_004_6.width, math_004_6.height = 140.0, 100.0
        math_005_4.width, math_005_4.height = 140.0, 100.0
        math_006_5.width, math_006_5.height = 140.0, 100.0
        combine_color_001_3.width, combine_color_001_3.height = 140.0, 100.0
        brightness_contrast_2.width, brightness_contrast_2.height = 140.0, 100.0

        #initialize nodegroup_468 links
        #separate_color_001_3.Red -> math_001_5.Value
        nodegroup_468.links.new(separate_color_001_3.outputs[0], math_001_5.inputs[1])
        #separate_color_5.Red -> math_001_5.Value
        nodegroup_468.links.new(separate_color_5.outputs[0], math_001_5.inputs[0])
        #math_003_5.Value -> math_006_5.Value
        nodegroup_468.links.new(math_003_5.outputs[0], math_006_5.inputs[0])
        #separate_color_5.Blue -> math_003_5.Value
        nodegroup_468.links.new(separate_color_5.outputs[2], math_003_5.inputs[0])
        #math_001_5.Value -> math_004_6.Value
        nodegroup_468.links.new(math_001_5.outputs[0], math_004_6.inputs[0])
        #separate_color_001_3.Green -> math_002_6.Value
        nodegroup_468.links.new(separate_color_001_3.outputs[1], math_002_6.inputs[1])
        #separate_color_001_3.Blue -> math_003_5.Value
        nodegroup_468.links.new(separate_color_001_3.outputs[2], math_003_5.inputs[1])
        #separate_color_5.Green -> math_002_6.Value
        nodegroup_468.links.new(separate_color_5.outputs[1], math_002_6.inputs[0])
        #math_002_6.Value -> math_005_4.Value
        nodegroup_468.links.new(math_002_6.outputs[0], math_005_4.inputs[0])
        #group_input_13.Diffuse -> separate_color_5.Color
        nodegroup_468.links.new(group_input_13.outputs[0], separate_color_5.inputs[0])
        #math_004_6.Value -> combine_color_001_3.Red
        nodegroup_468.links.new(math_004_6.outputs[0], combine_color_001_3.inputs[0])
        #math_005_4.Value -> combine_color_001_3.Green
        nodegroup_468.links.new(math_005_4.outputs[0], combine_color_001_3.inputs[1])
        #math_006_5.Value -> combine_color_001_3.Blue
        nodegroup_468.links.new(math_006_5.outputs[0], combine_color_001_3.inputs[2])
        #combine_color_001_3.Color -> group_output_13.Combined texture
        nodegroup_468.links.new(combine_color_001_3.outputs[0], group_output_13.inputs[0])
        #brightness_contrast_2.Color -> separate_color_001_3.Color
        nodegroup_468.links.new(brightness_contrast_2.outputs[0], separate_color_001_3.inputs[0])
        #group_input_13.RGB Detail -> brightness_contrast_2.Color
        nodegroup_468.links.new(group_input_13.outputs[1], brightness_contrast_2.inputs[0])
        #group_input_13.Bright -> brightness_contrast_2.Bright
        nodegroup_468.links.new(group_input_13.outputs[2], brightness_contrast_2.inputs[1])
        #group_input_13.Contrast -> brightness_contrast_2.Contrast
        nodegroup_468.links.new(group_input_13.outputs[3], brightness_contrast_2.inputs[2])
        return nodegroup_468

    nodegroup_468 = nodegroup_468_node_group()

    #initialize NodeGroup.469 node group
    def nodegroup_469_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.469")
        if existing is not None:
            return existing
        nodegroup_469 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.469")

        #initialize nodegroup_469 nodes
        #node Group Input
        group_input_14 = nodegroup_469.nodes.new("NodeGroupInput")
        group_input_14.name = "Group Input"
        #nodegroup_469 inputs
        #input Color
        compat.new_group_socket(nodegroup_469, 'INPUT', 'NodeSocketColor', "Color", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Value
        compat.new_group_socket(nodegroup_469, 'INPUT', 'NodeSocketFloat', "Value", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')



        #node Separate Color
        separate_color_6 = nodegroup_469.nodes.new("ShaderNodeSeparateColor")
        separate_color_6.name = "Separate Color"
        separate_color_6.mode = 'RGB'

        #node Math.015
        math_015_2 = nodegroup_469.nodes.new("ShaderNodeMath")
        math_015_2.name = "Math.015"
        math_015_2.operation = 'MULTIPLY'
        math_015_2.use_clamp = False
        #Value_002
        math_015_2.inputs[2].default_value = 0.5

        #node Math.016
        math_016_2 = nodegroup_469.nodes.new("ShaderNodeMath")
        math_016_2.name = "Math.016"
        math_016_2.operation = 'MULTIPLY'
        math_016_2.use_clamp = False
        #Value_002
        math_016_2.inputs[2].default_value = 0.5

        #node Combine Color
        combine_color_2 = nodegroup_469.nodes.new("ShaderNodeCombineColor")
        combine_color_2.name = "Combine Color"
        combine_color_2.mode = 'RGB'

        #node Math.014
        math_014_2 = nodegroup_469.nodes.new("ShaderNodeMath")
        math_014_2.name = "Math.014"
        math_014_2.operation = 'MULTIPLY'
        math_014_2.use_clamp = False
        #Value_002
        math_014_2.inputs[2].default_value = 0.5

        #node Group Output
        group_output_14 = nodegroup_469.nodes.new("NodeGroupOutput")
        group_output_14.name = "Group Output"
        group_output_14.is_active_output = True
        #nodegroup_469 outputs
        #output Color
        compat.new_group_socket(nodegroup_469, 'OUTPUT', 'NodeSocketColor', "Color", default_value=(0.0, 0.0, 0.0, 0.0), attribute_domain='POINT')




        #Set locations
        group_input_14.location = (-760.0, 80.0)
        separate_color_6.location = (-560.0, 180.0)
        math_015_2.location = (-60.0, -40.0)
        math_016_2.location = (-60.0, -220.0)
        combine_color_2.location = (160.0, 180.0)
        math_014_2.location = (-60.0, 140.0)
        group_output_14.location = (340.0, 180.0)

        #Set dimensions
        group_input_14.width, group_input_14.height = 140.0, 100.0
        separate_color_6.width, separate_color_6.height = 140.0, 100.0
        math_015_2.width, math_015_2.height = 140.0, 100.0
        math_016_2.width, math_016_2.height = 140.0, 100.0
        combine_color_2.width, combine_color_2.height = 140.0, 100.0
        math_014_2.width, math_014_2.height = 140.0, 100.0
        group_output_14.width, group_output_14.height = 140.0, 100.0

        #initialize nodegroup_469 links
        #math_015_2.Value -> combine_color_2.Green
        nodegroup_469.links.new(math_015_2.outputs[0], combine_color_2.inputs[1])
        #math_016_2.Value -> combine_color_2.Blue
        nodegroup_469.links.new(math_016_2.outputs[0], combine_color_2.inputs[2])
        #separate_color_6.Green -> math_015_2.Value
        nodegroup_469.links.new(separate_color_6.outputs[1], math_015_2.inputs[0])
        #separate_color_6.Blue -> math_016_2.Value
        nodegroup_469.links.new(separate_color_6.outputs[2], math_016_2.inputs[0])
        #separate_color_6.Red -> math_014_2.Value
        nodegroup_469.links.new(separate_color_6.outputs[0], math_014_2.inputs[0])
        #math_014_2.Value -> combine_color_2.Red
        nodegroup_469.links.new(math_014_2.outputs[0], combine_color_2.inputs[0])
        #group_input_14.Value -> math_016_2.Value
        nodegroup_469.links.new(group_input_14.outputs[1], math_016_2.inputs[1])
        #group_input_14.Value -> math_015_2.Value
        nodegroup_469.links.new(group_input_14.outputs[1], math_015_2.inputs[1])
        #group_input_14.Value -> math_014_2.Value
        nodegroup_469.links.new(group_input_14.outputs[1], math_014_2.inputs[1])
        #group_input_14.Color -> separate_color_6.Color
        nodegroup_469.links.new(group_input_14.outputs[0], separate_color_6.inputs[0])
        #combine_color_2.Color -> group_output_14.Color
        nodegroup_469.links.new(combine_color_2.outputs[0], group_output_14.inputs[0])
        return nodegroup_469

    nodegroup_469 = nodegroup_469_node_group()

    #initialize NodeGroup.470 node group
    def nodegroup_470_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.470")
        if existing is not None:
            return existing
        nodegroup_470 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.470")

        #initialize nodegroup_470 nodes
        #node Frame.002
        frame_002_2 = nodegroup_470.nodes.new("NodeFrame")
        frame_002_2.label = "factor "
        frame_002_2.name = "Frame.002"
        frame_002_2.label_size = 20
        frame_002_2.shrink = True

        #node Frame.004
        frame_004 = nodegroup_470.nodes.new("NodeFrame")
        frame_004.label = "AccumulatedWaters Y"
        frame_004.name = "Frame.004"
        frame_004.label_size = 20
        frame_004.shrink = True

        #node Frame.001
        frame_001 = nodegroup_470.nodes.new("NodeFrame")
        frame_001.label = "porosity"
        frame_001.name = "Frame.001"
        frame_001.label_size = 20
        frame_001.shrink = True

        #node Frame
        frame_2 = nodegroup_470.nodes.new("NodeFrame")
        frame_2.label = "metalness"
        frame_2.name = "Frame"
        frame_2.label_size = 20
        frame_2.shrink = True

        #node Frame.005
        frame_005 = nodegroup_470.nodes.new("NodeFrame")
        frame_005.label = "AccumulatedWater Mix"
        frame_005.name = "Frame.005"
        frame_005.label_size = 17
        frame_005.shrink = True

        #node Frame.003
        frame_003 = nodegroup_470.nodes.new("NodeFrame")
        frame_003.label = "AccumulatedWaters X"
        frame_003.name = "Frame.003"
        frame_003.label_size = 20
        frame_003.shrink = True

        #node Frame.006
        frame_006 = nodegroup_470.nodes.new("NodeFrame")
        frame_006.label = "WaterNormal"
        frame_006.name = "Frame.006"
        frame_006.label_size = 20
        frame_006.shrink = True

        #node Reroute.010
        reroute_010_2 = nodegroup_470.nodes.new("NodeReroute")
        reroute_010_2.name = "Reroute.010"
        #node Reroute.004
        reroute_004 = nodegroup_470.nodes.new("NodeReroute")
        reroute_004.name = "Reroute.004"
        #node Mix.004
        mix_004 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_004.name = "Mix.004"
        mix_004.blend_type = 'MIX'
        mix_004.clamp_factor = False
        mix_004.clamp_result = False
        mix_004.data_type = 'FLOAT'
        mix_004.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_004.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_004.inputs[2].default_value = 0.0
        #A_Vector
        mix_004.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_004.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_004.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_004.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.007
        mix_007_1 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_007_1.name = "Mix.007"
        mix_007_1.blend_type = 'MIX'
        mix_007_1.clamp_factor = False
        mix_007_1.clamp_result = False
        mix_007_1.data_type = 'VECTOR'
        mix_007_1.factor_mode = 'UNIFORM'
        #A_Float
        mix_007_1.inputs[2].default_value = 0.0
        #B_Float
        mix_007_1.inputs[3].default_value = 0.0
        #A_Color
        mix_007_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_007_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Math.007
        math_007_4 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_007_4.name = "Math.007"
        math_007_4.operation = 'MULTIPLY'
        math_007_4.use_clamp = False
        #Value_002
        math_007_4.inputs[2].default_value = 0.5

        #node Math.005
        math_005_5 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_005_5.name = "Math.005"
        math_005_5.operation = 'SUBTRACT'
        math_005_5.use_clamp = False
        #Value
        math_005_5.inputs[0].default_value = 1.0
        #Value_002
        math_005_5.inputs[2].default_value = 0.5

        #node Mix.005
        mix_005 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_005.name = "Mix.005"
        mix_005.hide = True
        mix_005.blend_type = 'MIX'
        mix_005.clamp_factor = False
        mix_005.clamp_result = False
        mix_005.data_type = 'RGBA'
        mix_005.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_005.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_005.inputs[2].default_value = 0.0
        #B_Float
        mix_005.inputs[3].default_value = 0.0
        #A_Vector
        mix_005.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_005.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Math.010
        math_010_2 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_010_2.name = "Math.010"
        math_010_2.operation = 'DIVIDE'
        math_010_2.use_clamp = False
        #Value_001
        math_010_2.inputs[1].default_value = 0.4000000059604645
        #Value_002
        math_010_2.inputs[2].default_value = 0.5

        #node Math.009
        math_009_2 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_009_2.name = "Math.009"
        math_009_2.operation = 'SUBTRACT'
        math_009_2.use_clamp = False
        #Value_002
        math_009_2.inputs[2].default_value = 0.5

        #node Clamp.002
        clamp_002_2 = nodegroup_470.nodes.new("ShaderNodeClamp")
        clamp_002_2.name = "Clamp.002"
        clamp_002_2.clamp_type = 'MINMAX'
        #Min
        clamp_002_2.inputs[1].default_value = 0.0
        #Max
        clamp_002_2.inputs[2].default_value = 1.0

        #node Reroute.007
        reroute_007_2 = nodegroup_470.nodes.new("NodeReroute")
        reroute_007_2.name = "Reroute.007"
        #node Reroute.008
        reroute_008_2 = nodegroup_470.nodes.new("NodeReroute")
        reroute_008_2.name = "Reroute.008"
        #node Mix Shader.002
        mix_shader_002_3 = nodegroup_470.nodes.new("ShaderNodeMixShader")
        mix_shader_002_3.name = "Mix Shader.002"
        mix_shader_002_3.hide = True

        #node Add Shader
        add_shader_1 = nodegroup_470.nodes.new("ShaderNodeAddShader")
        add_shader_1.name = "Add Shader"
        add_shader_1.hide = True

        #node Glossy BSDF.001
        glossy_bsdf_001 = nodegroup_470.nodes.new("ShaderNodeBsdfGlossy")
        glossy_bsdf_001.name = "Glossy BSDF.001"
        glossy_bsdf_001.distribution = 'GGX'
        #Weight

        #node Diffuse BSDF
        diffuse_bsdf_1 = nodegroup_470.nodes.new("ShaderNodeBsdfDiffuse")
        diffuse_bsdf_1.name = "Diffuse BSDF"
        #Roughness
        diffuse_bsdf_1.inputs['Roughness'].default_value = 0.0
        #Weight

        #node Reroute
        reroute_4 = nodegroup_470.nodes.new("NodeReroute")
        reroute_4.name = "Reroute"
        #node Mix.006
        mix_006 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_006.name = "Mix.006"
        mix_006.hide = True
        mix_006.blend_type = 'MIX'
        mix_006.clamp_factor = True
        mix_006.clamp_result = False
        mix_006.data_type = 'VECTOR'
        mix_006.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_006.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_006.inputs[2].default_value = 0.0
        #B_Float
        mix_006.inputs[3].default_value = 0.0
        #A_Color
        mix_006.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_006.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Math.001
        math_001_6 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_001_6.name = "Math.001"
        math_001_6.operation = 'SUBTRACT'
        math_001_6.use_clamp = False
        #Value_001
        math_001_6.inputs[1].default_value = 0.5
        #Value_002
        math_001_6.inputs[2].default_value = 0.5

        #node Math
        math_3 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_3.name = "Math"
        math_3.operation = 'SUBTRACT'
        math_3.use_clamp = False
        #Value
        math_3.inputs[0].default_value = 1.0
        #Value_002
        math_3.inputs[2].default_value = 0.5

        #node Math.002
        math_002_7 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_002_7.name = "Math.002"
        math_002_7.operation = 'DIVIDE'
        math_002_7.use_clamp = False
        #Value_001
        math_002_7.inputs[1].default_value = 0.40000012516975403
        #Value_002
        math_002_7.inputs[2].default_value = 0.5

        #node Clamp
        clamp = nodegroup_470.nodes.new("ShaderNodeClamp")
        clamp.name = "Clamp"
        clamp.clamp_type = 'MINMAX'
        #Min
        clamp.inputs[1].default_value = 0.0
        #Max
        clamp.inputs[2].default_value = 1.0

        #node Vector Math
        vector_math = nodegroup_470.nodes.new("ShaderNodeVectorMath")
        vector_math.name = "Vector Math"
        vector_math.operation = 'DOT_PRODUCT'
        #Vector_001
        vector_math.inputs[1].default_value = (0.33000001311302185, 0.33000001311302185, 0.33000001311302185)
        #Vector_002
        vector_math.inputs[2].default_value = (0.0, 0.0, 0.0)
        #Scale
        vector_math.inputs[3].default_value = 1.0

        #node Math.003
        math_003_6 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_003_6.name = "Math.003"
        math_003_6.operation = 'MULTIPLY'
        math_003_6.use_clamp = False
        #Value_001
        math_003_6.inputs[1].default_value = 1000.0
        #Value_002
        math_003_6.inputs[2].default_value = 0.5

        #node Clamp.001
        clamp_001_2 = nodegroup_470.nodes.new("ShaderNodeClamp")
        clamp_001_2.name = "Clamp.001"
        clamp_001_2.clamp_type = 'MINMAX'
        #Min
        clamp_001_2.inputs[1].default_value = 0.0
        #Max
        clamp_001_2.inputs[2].default_value = 1.0000001192092896

        #node Math.004
        math_004_7 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_004_7.name = "Math.004"
        math_004_7.operation = 'SUBTRACT'
        math_004_7.use_clamp = False
        #Value_001
        math_004_7.inputs[1].default_value = 500.0
        #Value_002
        math_004_7.inputs[2].default_value = 0.5

        #node Reroute.006
        reroute_006_2 = nodegroup_470.nodes.new("NodeReroute")
        reroute_006_2.name = "Reroute.006"
        #node Mix.003
        mix_003_3 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_003_3.name = "Mix.003"
        mix_003_3.hide = True
        mix_003_3.blend_type = 'MIX'
        mix_003_3.clamp_factor = True
        mix_003_3.clamp_result = False
        mix_003_3.data_type = 'FLOAT'
        mix_003_3.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_003_3.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_003_3.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_003_3.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_003_3.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_003_3.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Fresnel.001
        fresnel_001 = nodegroup_470.nodes.new("ShaderNodeFresnel")
        fresnel_001.name = "Fresnel.001"
        fresnel_001.hide = True

        #node Normal Map
        normal_map_1 = nodegroup_470.nodes.new("ShaderNodeNormalMap")
        normal_map_1.name = "Normal Map"
        normal_map_1.hide = True
        normal_map_1.space = 'TANGENT'
        normal_map_1.uv_map = ""
        #Strength
        normal_map_1.inputs[0].default_value = 1.0
        #Color
        normal_map_1.inputs[1].default_value = (0.5, 0.5, 1.0, 1.0)

        #node Mix Shader.003
        mix_shader_003_2 = nodegroup_470.nodes.new("ShaderNodeMixShader")
        mix_shader_003_2.name = "Mix Shader.003"

        #node Math.014
        math_014_3 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_014_3.name = "Math.014"
        math_014_3.operation = 'MAXIMUM'
        math_014_3.use_clamp = False
        #Value_001
        math_014_3.inputs[1].default_value = 0.0010000000474974513
        #Value_002
        math_014_3.inputs[2].default_value = 0.5

        #node Math.013
        math_013_2 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_013_2.name = "Math.013"
        math_013_2.operation = 'SUBTRACT'
        math_013_2.use_clamp = True
        #Value_002
        math_013_2.inputs[2].default_value = 0.5

        #node Math.012
        math_012_2 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_012_2.name = "Math.012"
        math_012_2.operation = 'MAXIMUM'
        math_012_2.use_clamp = False
        #Value_002
        math_012_2.inputs[2].default_value = 0.5

        #node Map Range.001
        map_range_001 = nodegroup_470.nodes.new("ShaderNodeMapRange")
        map_range_001.name = "Map Range.001"
        map_range_001.clamp = True
        map_range_001.data_type = 'FLOAT'
        map_range_001.interpolation_type = 'SMOOTHSTEP'
        #From Min
        map_range_001.inputs[1].default_value = 0.0
        #To Min
        map_range_001.inputs[3].default_value = 0.0
        #To Max
        map_range_001.inputs[4].default_value = 1.0
        #Steps
        map_range_001.inputs[5].default_value = 4.0
        #Vector
        map_range_001.inputs[6].default_value = (0.0, 0.0, 0.0)
        #From_Min_FLOAT3
        map_range_001.inputs[7].default_value = (0.0, 0.0, 0.0)
        #From_Max_FLOAT3
        map_range_001.inputs[8].default_value = (1.0, 1.0, 1.0)
        #To_Min_FLOAT3
        map_range_001.inputs[9].default_value = (0.0, 0.0, 0.0)
        #To_Max_FLOAT3
        map_range_001.inputs[10].default_value = (1.0, 1.0, 1.0)
        #Steps_FLOAT3
        map_range_001.inputs[11].default_value = (4.0, 4.0, 4.0)

        #node Reroute.003
        reroute_003_2 = nodegroup_470.nodes.new("NodeReroute")
        reroute_003_2.name = "Reroute.003"
        #node Math.011
        math_011_2 = nodegroup_470.nodes.new("ShaderNodeMath")
        math_011_2.name = "Math.011"
        math_011_2.operation = 'MAXIMUM'
        math_011_2.use_clamp = False
        #Value_002
        math_011_2.inputs[2].default_value = -47.900001525878906

        #node Mix.009
        mix_009_1 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_009_1.label = "Use Complex Wetness"
        mix_009_1.name = "Mix.009"
        mix_009_1.blend_type = 'MIX'
        mix_009_1.clamp_factor = True
        mix_009_1.clamp_result = False
        mix_009_1.data_type = 'FLOAT'
        mix_009_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_009_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_009_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_009_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_009_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_009_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Reroute.013
        reroute_013 = nodegroup_470.nodes.new("NodeReroute")
        reroute_013.name = "Reroute.013"
        #node Mix.002
        mix_002_2 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_002_2.label = "Complex wetness"
        mix_002_2.name = "Mix.002"
        mix_002_2.blend_type = 'MIX'
        mix_002_2.clamp_factor = True
        mix_002_2.clamp_result = False
        mix_002_2.data_type = 'FLOAT'
        mix_002_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_002_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_002_2.inputs[2].default_value = 1.0
        #A_Vector
        mix_002_2.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_002_2.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_002_2.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_002_2.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.008
        mix_008 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_008.label = "Simple Wetness"
        mix_008.name = "Mix.008"
        mix_008.blend_type = 'MIX'
        mix_008.clamp_factor = True
        mix_008.clamp_result = False
        mix_008.data_type = 'FLOAT'
        mix_008.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_008.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_008.inputs[2].default_value = 1.0
        #A_Vector
        mix_008.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_008.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_008.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_008.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Reroute.012
        reroute_012_2 = nodegroup_470.nodes.new("NodeReroute")
        reroute_012_2.name = "Reroute.012"
        #node Mix
        mix_5 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_5.name = "Mix"
        mix_5.blend_type = 'MIX'
        mix_5.clamp_factor = False
        mix_5.clamp_result = False
        mix_5.data_type = 'FLOAT'
        mix_5.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_5.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_5.inputs[2].default_value = 0.20000000298023224
        #B_Float
        mix_5.inputs[3].default_value = 1.0
        #A_Vector
        mix_5.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_5.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_5.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_5.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Group Input
        group_input_15 = nodegroup_470.nodes.new("NodeGroupInput")
        group_input_15.name = "Group Input"
        #nodegroup_470 inputs
        #input Use Frensel
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Use Frensel", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Frensel IOR
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Frensel IOR", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Frensel Normal Map
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Frensel Normal Map", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Enable SSS
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Enable SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Diffuse
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketColor', "Diffuse", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input Diffuse for wetness ver SSS
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketColor', "Diffuse for wetness ver SSS", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input Roughness
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Roughness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input NormalMap
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketVector', "NormalMap", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Gloss
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Gloss", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Wetness
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Wetness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Use Complex Wetness
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Use Complex Wetness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Control sharpness HMap
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Control sharpness HMap", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Height map
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Height map", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Puddle height
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Puddle height", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Puddle generated strench
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Puddle generated strench", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Puddle generated tex
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Puddle generated tex", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Rain Intensity
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Rain Intensity", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Rain Normal Strench
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketFloat', "Rain Normal Strench", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Normal map rain
        compat.new_group_socket(nodegroup_470, 'INPUT', 'NodeSocketVector', "Normal map rain", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group Output
        group_output_15 = nodegroup_470.nodes.new("NodeGroupOutput")
        group_output_15.name = "Group Output"
        group_output_15.is_active_output = True
        #nodegroup_470 outputs
        #output BSDF
        compat.new_group_socket(nodegroup_470, 'OUTPUT', 'NodeSocketShader', "BSDF", attribute_domain='POINT')

        #output Wet Diffuse
        compat.new_group_socket(nodegroup_470, 'OUTPUT', 'NodeSocketColor', "Wet Diffuse", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')



        #node Group
        group = nodegroup_470.nodes.new("ShaderNodeGroup")
        group.label = "MulDif"
        group.name = "Group"
        group.node_tree = nodegroup_469

        #node Reroute.001
        reroute_001_4 = nodegroup_470.nodes.new("NodeReroute")
        reroute_001_4.name = "Reroute.001"
        #node Reroute.005
        reroute_005 = nodegroup_470.nodes.new("NodeReroute")
        reroute_005.name = "Reroute.005"
        #node Fresnel.002
        fresnel_002 = nodegroup_470.nodes.new("ShaderNodeFresnel")
        fresnel_002.name = "Fresnel.002"
        fresnel_002.hide = True
        #IOR
        fresnel_002.inputs[0].default_value = 1.3300000429153442
        #Normal
        fresnel_002.inputs[1].default_value = (0.0, 0.0, 0.0)

        #node Mix.001
        mix_001_1 = nodegroup_470.nodes.new("ShaderNodeMix")
        mix_001_1.name = "Mix.001"
        mix_001_1.blend_type = 'MIX'
        mix_001_1.clamp_factor = False
        mix_001_1.clamp_result = False
        mix_001_1.data_type = 'VECTOR'
        mix_001_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_001_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_001_1.inputs[2].default_value = 0.0
        #B_Float
        mix_001_1.inputs[3].default_value = 0.0
        #A_Color
        mix_001_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_001_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Normal Map.002
        normal_map_002_1 = nodegroup_470.nodes.new("ShaderNodeNormalMap")
        normal_map_002_1.name = "Normal Map.002"
        normal_map_002_1.hide = True
        normal_map_002_1.space = 'TANGENT'
        normal_map_002_1.uv_map = ""
        #Strength
        normal_map_002_1.inputs[0].default_value = 1.0
        #Color
        normal_map_002_1.inputs[1].default_value = (0.5, 0.5, 1.0, 1.0)

        #node Normal Map.001
        normal_map_001_1 = nodegroup_470.nodes.new("ShaderNodeNormalMap")
        normal_map_001_1.name = "Normal Map.001"
        normal_map_001_1.hide = True
        normal_map_001_1.space = 'TANGENT'
        normal_map_001_1.uv_map = ""

        #node Clamp.003
        clamp_003_2 = nodegroup_470.nodes.new("ShaderNodeClamp")
        clamp_003_2.name = "Clamp.003"
        clamp_003_2.clamp_type = 'RANGE'
        #Min
        clamp_003_2.inputs[1].default_value = 0.0
        #Max
        clamp_003_2.inputs[2].default_value = 1.0

        #node Reroute.014
        reroute_014 = nodegroup_470.nodes.new("NodeReroute")
        reroute_014.name = "Reroute.014"
        #node Reroute.011
        reroute_011_2 = nodegroup_470.nodes.new("NodeReroute")
        reroute_011_2.name = "Reroute.011"
        #node Reroute.002
        reroute_002_3 = nodegroup_470.nodes.new("NodeReroute")
        reroute_002_3.name = "Reroute.002"
        #node Reroute.009
        reroute_009 = nodegroup_470.nodes.new("NodeReroute")
        reroute_009.name = "Reroute.009"
        #Set parents
        math_007_4.parent = frame_002_2
        math_005_5.parent = frame_002_2
        math_010_2.parent = frame_004
        math_009_2.parent = frame_004
        clamp_002_2.parent = frame_004
        math_001_6.parent = frame_001
        math_3.parent = frame_001
        math_002_7.parent = frame_001
        clamp.parent = frame_001
        vector_math.parent = frame_2
        math_003_6.parent = frame_2
        clamp_001_2.parent = frame_2
        math_004_7.parent = frame_2
        math_014_3.parent = frame_003
        math_013_2.parent = frame_003
        math_012_2.parent = frame_003
        map_range_001.parent = frame_003
        reroute_003_2.parent = frame_003
        math_011_2.parent = frame_005
        mix_5.parent = frame_002_2
        mix_001_1.parent = frame_006
        normal_map_002_1.parent = frame_006
        normal_map_001_1.parent = frame_006
        clamp_003_2.parent = frame_006
        reroute_014.parent = frame_006
        reroute_011_2.parent = frame_006
        reroute_002_3.parent = frame_006
        reroute_009.parent = frame_003

        #Set locations
        frame_002_2.location = (-999.0, -708.0)
        frame_004.location = (-358.0, 289.0)
        frame_001.location = (-1040.0, -417.0)
        frame_2.location = (-1042.0, -894.0)
        frame_005.location = (-27.00004005432129, 240.0)
        frame_003.location = (-77.0, 1062.0)
        frame_006.location = (-680.0, 354.0)
        reroute_010_2.location = (160.0, -40.0)
        reroute_004.location = (160.0, -60.0)
        mix_004.location = (1100.0001220703125, -460.0)
        mix_007_1.location = (1100.0001220703125, -660.0)
        math_007_4.location = (348.49420166015625, 220.232421875)
        math_005_5.location = (149.3739471435547, 368.3718566894531)
        mix_005.location = (-2020.0, -20.0)
        math_010_2.location = (-1182.0, -1649.0)
        math_009_2.location = (-1352.0, -1649.0)
        clamp_002_2.location = (-922.0, -1649.0)
        reroute_007_2.location = (540.0, 60.0)
        reroute_008_2.location = (540.0, 40.0)
        mix_shader_002_3.location = (2180.0, 40.0)
        add_shader_1.location = (2180.0, -20.0)
        glossy_bsdf_001.location = (1560.0, -200.0)
        diffuse_bsdf_1.location = (1560.0, -60.0)
        reroute_4.location = (160.0, -20.0)
        mix_006.location = (700.0, 0.0)
        math_001_6.location = (-474.8150939941406, 115.84393310546875)
        math_3.location = (-649.8529052734375, 116.69400024414062)
        math_002_7.location = (-277.4112548828125, 114.16535949707031)
        clamp.location = (-57.357643127441406, 103.85708618164062)
        vector_math.location = (-647.6796875, 340.9381408691406)
        math_003_6.location = (-433.16253662109375, 346.3077087402344)
        clamp_001_2.location = (-51.97265625, 353.8877258300781)
        math_004_7.location = (-231.69000244140625, 351.04522705078125)
        reroute_006_2.location = (540.0, 80.0)
        mix_003_3.location = (1800.0, 40.0)
        fresnel_001.location = (880.0, 20.0)
        normal_map_1.location = (460.0, 20.0)
        mix_shader_003_2.location = (2440.0, 140.0)
        math_014_3.location = (-1703.0, -1962.0)
        math_013_2.location = (-1503.0, -2142.0)
        math_012_2.location = (-1703.0, -2142.0)
        map_range_001.location = (-1203.0, -2082.0)
        reroute_003_2.location = (-1543.0, -2322.0)
        math_011_2.location = (-663.0, -1296.0)
        mix_009_1.location = (399.5306091308594, -358.97052001953125)
        reroute_013.location = (200.0, -120.0)
        mix_002_2.location = (80.0, -480.0)
        mix_008.location = (80.0, -280.0)
        reroute_012_2.location = (-180.0, -100.0)
        mix_5.location = (558.8569946289062, 236.9274444580078)
        group_input_15.location = (-2900.0, 100.0)
        group_output_15.location = (2820.0, -1020.0)
        group.location = (1100.0001220703125, -300.0)
        reroute_001_4.location = (820.0, 60.0)
        reroute_005.location = (640.0, 40.0)
        fresnel_002.location = (880.0, 60.0)
        mix_001_1.location = (-600.0, -1954.0)
        normal_map_002_1.location = (-840.0, -2094.0)
        normal_map_001_1.location = (-840.0, -2134.0)
        clamp_003_2.location = (-1000.0, -1974.0)
        reroute_014.location = (-1060.0, -2054.0)
        reroute_011_2.location = (-1060.0, -2134.0)
        reroute_002_3.location = (-1060.0, -2154.0)
        reroute_009.location = (-1763.0, -2322.0)

        #Set dimensions
        frame_002_2.width, frame_002_2.height = 610.0, 379.0
        frame_004.width, frame_004.height = 630.0, 224.0
        frame_001.width, frame_001.height = 793.0, 232.0
        frame_2.width, frame_2.height = 796.0, 272.0
        frame_005.width, frame_005.height = 199.99996948242188, 220.25
        frame_003.width, frame_003.height = 768.0, 438.0
        frame_006.width, frame_006.height = 668.0, 278.0
        reroute_010_2.width, reroute_010_2.height = 16.0, 100.0
        reroute_004.width, reroute_004.height = 16.0, 100.0
        mix_004.width, mix_004.height = 140.0, 100.0
        mix_007_1.width, mix_007_1.height = 140.0, 100.0
        math_007_4.width, math_007_4.height = 140.0, 100.0
        math_005_5.width, math_005_5.height = 140.0, 100.0
        mix_005.width, mix_005.height = 140.0, 100.0
        math_010_2.width, math_010_2.height = 140.0, 100.0
        math_009_2.width, math_009_2.height = 140.0, 100.0
        clamp_002_2.width, clamp_002_2.height = 140.0, 100.0
        reroute_007_2.width, reroute_007_2.height = 16.0, 100.0
        reroute_008_2.width, reroute_008_2.height = 16.0, 100.0
        mix_shader_002_3.width, mix_shader_002_3.height = 140.0, 100.0
        add_shader_1.width, add_shader_1.height = 140.0, 100.0
        glossy_bsdf_001.width, glossy_bsdf_001.height = 150.0, 100.0
        diffuse_bsdf_1.width, diffuse_bsdf_1.height = 150.0, 100.0
        reroute_4.width, reroute_4.height = 16.0, 100.0
        mix_006.width, mix_006.height = 140.0, 100.0
        math_001_6.width, math_001_6.height = 140.0, 100.0
        math_3.width, math_3.height = 140.0, 100.0
        math_002_7.width, math_002_7.height = 140.0, 100.0
        clamp.width, clamp.height = 140.0, 100.0
        vector_math.width, vector_math.height = 140.0, 100.0
        math_003_6.width, math_003_6.height = 140.0, 100.0
        clamp_001_2.width, clamp_001_2.height = 140.0, 100.0
        math_004_7.width, math_004_7.height = 140.0, 100.0
        reroute_006_2.width, reroute_006_2.height = 16.0, 100.0
        mix_003_3.width, mix_003_3.height = 140.0, 100.0
        fresnel_001.width, fresnel_001.height = 140.0, 100.0
        normal_map_1.width, normal_map_1.height = 159.0909423828125, 100.0
        mix_shader_003_2.width, mix_shader_003_2.height = 140.0, 100.0
        math_014_3.width, math_014_3.height = 140.0, 100.0
        math_013_2.width, math_013_2.height = 140.0, 100.0
        math_012_2.width, math_012_2.height = 140.0, 100.0
        map_range_001.width, map_range_001.height = 140.0, 100.0
        reroute_003_2.width, reroute_003_2.height = 16.0, 100.0
        math_011_2.width, math_011_2.height = 140.0, 100.0
        mix_009_1.width, mix_009_1.height = 140.0, 100.0
        reroute_013.width, reroute_013.height = 16.0, 100.0
        mix_002_2.width, mix_002_2.height = 140.0, 100.0
        mix_008.width, mix_008.height = 140.0, 100.0
        reroute_012_2.width, reroute_012_2.height = 16.0, 100.0
        mix_5.width, mix_5.height = 140.0, 100.0
        group_input_15.width, group_input_15.height = 204.1685791015625, 100.0
        group_output_15.width, group_output_15.height = 140.0, 100.0
        group.width, group.height = 140.0, 100.0
        reroute_001_4.width, reroute_001_4.height = 16.0, 100.0
        reroute_005.width, reroute_005.height = 16.0, 100.0
        fresnel_002.width, fresnel_002.height = 140.0, 100.0
        mix_001_1.width, mix_001_1.height = 140.0, 100.0
        normal_map_002_1.width, normal_map_002_1.height = 144.2662353515625, 100.0
        normal_map_001_1.width, normal_map_001_1.height = 150.0, 100.0
        clamp_003_2.width, clamp_003_2.height = 140.0, 100.0
        reroute_014.width, reroute_014.height = 16.0, 100.0
        reroute_011_2.width, reroute_011_2.height = 16.0, 100.0
        reroute_002_3.width, reroute_002_3.height = 16.0, 100.0
        reroute_009.width, reroute_009.height = 16.0, 100.0

        #initialize nodegroup_470 links
        #group_input_15.NormalMap -> reroute_004.Input
        nodegroup_470.links.new(group_input_15.outputs[7], reroute_004.inputs[0])
        #math_3.Value -> math_001_6.Value
        nodegroup_470.links.new(math_3.outputs[0], math_001_6.inputs[0])
        #math_001_6.Value -> math_002_7.Value
        nodegroup_470.links.new(math_001_6.outputs[0], math_002_7.inputs[0])
        #math_002_7.Value -> clamp.Value
        nodegroup_470.links.new(math_002_7.outputs[0], clamp.inputs[0])
        #vector_math.Value -> math_003_6.Value
        nodegroup_470.links.new(vector_math.outputs[1], math_003_6.inputs[0])
        #math_003_6.Value -> math_004_7.Value
        nodegroup_470.links.new(math_003_6.outputs[0], math_004_7.inputs[0])
        #math_004_7.Value -> clamp_001_2.Value
        nodegroup_470.links.new(math_004_7.outputs[0], clamp_001_2.inputs[0])
        #clamp.Result -> math_005_5.Value
        nodegroup_470.links.new(clamp.outputs[0], math_005_5.inputs[1])
        #clamp_001_2.Result -> math_007_4.Value
        nodegroup_470.links.new(clamp_001_2.outputs[0], math_007_4.inputs[1])
        #math_007_4.Value -> mix_5.Factor
        nodegroup_470.links.new(math_007_4.outputs[0], mix_5.inputs[0])
        #group_input_15.Diffuse for wetness ver SSS -> mix_005.B
        nodegroup_470.links.new(group_input_15.outputs[5], mix_005.inputs[7])
        #mix_005.Result -> vector_math.Vector
        nodegroup_470.links.new(mix_005.outputs[2], vector_math.inputs[0])
        #group_input_15.Enable SSS -> mix_005.Factor
        nodegroup_470.links.new(group_input_15.outputs[3], mix_005.inputs[0])
        #math_005_5.Value -> math_007_4.Value
        nodegroup_470.links.new(math_005_5.outputs[0], math_007_4.inputs[0])
        #diffuse_bsdf_1.BSDF -> add_shader_1.Shader
        nodegroup_470.links.new(diffuse_bsdf_1.outputs[0], add_shader_1.inputs[0])
        #reroute_004.Output -> mix_006.B
        nodegroup_470.links.new(reroute_004.outputs[0], mix_006.inputs[5])
        #mix_006.Result -> fresnel_001.Normal
        nodegroup_470.links.new(mix_006.outputs[1], fresnel_001.inputs[1])
        #diffuse_bsdf_1.BSDF -> mix_shader_002_3.Shader
        nodegroup_470.links.new(diffuse_bsdf_1.outputs[0], mix_shader_002_3.inputs[1])
        #reroute_005.Output -> mix_006.Factor
        nodegroup_470.links.new(reroute_005.outputs[0], mix_006.inputs[0])
        #group_input_15.Use Frensel -> reroute_006_2.Input
        nodegroup_470.links.new(group_input_15.outputs[0], reroute_006_2.inputs[0])
        #group_input_15.Frensel IOR -> reroute_007_2.Input
        nodegroup_470.links.new(group_input_15.outputs[1], reroute_007_2.inputs[0])
        #group_input_15.Frensel Normal Map -> reroute_008_2.Input
        nodegroup_470.links.new(group_input_15.outputs[2], reroute_008_2.inputs[0])
        #reroute_008_2.Output -> reroute_005.Input
        nodegroup_470.links.new(reroute_008_2.outputs[0], reroute_005.inputs[0])
        #mix_shader_002_3.Shader -> mix_shader_003_2.Shader
        nodegroup_470.links.new(mix_shader_002_3.outputs[0], mix_shader_003_2.inputs[2])
        #add_shader_1.Shader -> mix_shader_003_2.Shader
        nodegroup_470.links.new(add_shader_1.outputs[0], mix_shader_003_2.inputs[1])
        #normal_map_1.Normal -> mix_006.A
        nodegroup_470.links.new(normal_map_1.outputs[0], mix_006.inputs[4])
        #group_input_15.Diffuse -> mix_005.A
        nodegroup_470.links.new(group_input_15.outputs[4], mix_005.inputs[6])
        #mix_005.Result -> reroute_4.Input
        nodegroup_470.links.new(mix_005.outputs[2], reroute_4.inputs[0])
        #reroute_001_4.Output -> fresnel_001.IOR
        nodegroup_470.links.new(reroute_001_4.outputs[0], fresnel_001.inputs[0])
        #group_input_15.Roughness -> reroute_010_2.Input
        nodegroup_470.links.new(group_input_15.outputs[6], reroute_010_2.inputs[0])
        #glossy_bsdf_001.BSDF -> add_shader_1.Shader
        nodegroup_470.links.new(glossy_bsdf_001.outputs[0], add_shader_1.inputs[1])
        #glossy_bsdf_001.BSDF -> mix_shader_002_3.Shader
        nodegroup_470.links.new(glossy_bsdf_001.outputs[0], mix_shader_002_3.inputs[2])
        #math_009_2.Value -> math_010_2.Value
        nodegroup_470.links.new(math_009_2.outputs[0], math_010_2.inputs[0])
        #math_010_2.Value -> clamp_002_2.Value
        nodegroup_470.links.new(math_010_2.outputs[0], clamp_002_2.inputs[0])
        #clamp_002_2.Result -> math_011_2.Value
        nodegroup_470.links.new(clamp_002_2.outputs[0], math_011_2.inputs[1])
        #normal_map_001_1.Normal -> mix_001_1.B
        nodegroup_470.links.new(normal_map_001_1.outputs[0], mix_001_1.inputs[5])
        #mix_007_1.Result -> glossy_bsdf_001.Normal
        nodegroup_470.links.new(mix_007_1.outputs[1], glossy_bsdf_001.inputs['Normal'])
        #mix_007_1.Result -> diffuse_bsdf_1.Normal
        nodegroup_470.links.new(mix_007_1.outputs[1], diffuse_bsdf_1.inputs['Normal'])
        #mix_001_1.Result -> mix_007_1.B
        nodegroup_470.links.new(mix_001_1.outputs[1], mix_007_1.inputs[5])
        #reroute_004.Output -> mix_007_1.A
        nodegroup_470.links.new(reroute_004.outputs[0], mix_007_1.inputs[4])
        #reroute_010_2.Output -> mix_004.B
        nodegroup_470.links.new(reroute_010_2.outputs[0], mix_004.inputs[3])
        #math_011_2.Value -> mix_007_1.Factor
        nodegroup_470.links.new(math_011_2.outputs[0], mix_007_1.inputs[0])
        #clamp_003_2.Result -> mix_001_1.Factor
        nodegroup_470.links.new(clamp_003_2.outputs[0], mix_001_1.inputs[0])
        #math_011_2.Value -> mix_007_1.Factor
        nodegroup_470.links.new(math_011_2.outputs[0], mix_007_1.inputs[1])
        #mix_004.Result -> glossy_bsdf_001.Roughness
        nodegroup_470.links.new(mix_004.outputs[0], glossy_bsdf_001.inputs['Roughness'])
        #mix_5.Result -> mix_002_2.B
        nodegroup_470.links.new(mix_5.outputs[0], mix_002_2.inputs[3])
        #group.Color -> diffuse_bsdf_1.Color
        nodegroup_470.links.new(group.outputs[0], diffuse_bsdf_1.inputs['Color'])
        #reroute_4.Output -> group.Color
        nodegroup_470.links.new(reroute_4.outputs[0], group.inputs[0])
        #group.Color -> glossy_bsdf_001.Color
        nodegroup_470.links.new(group.outputs[0], glossy_bsdf_001.inputs['Color'])
        #math_011_2.Value -> mix_002_2.Factor
        nodegroup_470.links.new(math_011_2.outputs[0], mix_002_2.inputs[0])
        #reroute_006_2.Output -> mix_shader_003_2.Fac
        nodegroup_470.links.new(reroute_006_2.outputs[0], mix_shader_003_2.inputs[0])
        #group.Color -> group_output_15.Wet Diffuse
        nodegroup_470.links.new(group.outputs[0], group_output_15.inputs[1])
        #mix_003_3.Result -> mix_shader_002_3.Fac
        nodegroup_470.links.new(mix_003_3.outputs[0], mix_shader_002_3.inputs[0])
        #fresnel_001.Fac -> mix_003_3.B
        nodegroup_470.links.new(fresnel_001.outputs[0], mix_003_3.inputs[3])
        #fresnel_002.Fac -> mix_003_3.A
        nodegroup_470.links.new(fresnel_002.outputs[0], mix_003_3.inputs[2])
        #reroute_007_2.Output -> reroute_001_4.Input
        nodegroup_470.links.new(reroute_007_2.outputs[0], reroute_001_4.inputs[0])
        #group_input_15.Gloss -> math_3.Value
        nodegroup_470.links.new(group_input_15.outputs[8], math_3.inputs[1])
        #reroute_002_3.Output -> normal_map_001_1.Color
        nodegroup_470.links.new(reroute_002_3.outputs[0], normal_map_001_1.inputs[1])
        #math_014_3.Value -> map_range_001.From Max
        nodegroup_470.links.new(math_014_3.outputs[0], map_range_001.inputs[2])
        #math_013_2.Value -> map_range_001.Value
        nodegroup_470.links.new(math_013_2.outputs[0], map_range_001.inputs[0])
        #math_012_2.Value -> math_013_2.Value
        nodegroup_470.links.new(math_012_2.outputs[0], math_013_2.inputs[0])
        #map_range_001.Result -> math_011_2.Value
        nodegroup_470.links.new(map_range_001.outputs[0], math_011_2.inputs[0])
        #mix_shader_003_2.Shader -> group_output_15.BSDF
        nodegroup_470.links.new(mix_shader_003_2.outputs[0], group_output_15.inputs[0])
        #reroute_003_2.Output -> math_013_2.Value
        nodegroup_470.links.new(reroute_003_2.outputs[0], math_013_2.inputs[1])
        #reroute_009.Output -> reroute_003_2.Input
        nodegroup_470.links.new(reroute_009.outputs[0], reroute_003_2.inputs[0])
        #reroute_011_2.Output -> normal_map_001_1.Strength
        nodegroup_470.links.new(reroute_011_2.outputs[0], normal_map_001_1.inputs[0])
        #group_input_15.Wetness -> reroute_012_2.Input
        nodegroup_470.links.new(group_input_15.outputs[9], reroute_012_2.inputs[0])
        #mix_009_1.Result -> group.Value
        nodegroup_470.links.new(mix_009_1.outputs[0], group.inputs[1])
        #mix_009_1.Result -> mix_004.Factor
        nodegroup_470.links.new(mix_009_1.outputs[0], mix_004.inputs[0])
        #mix_009_1.Result -> mix_003_3.Factor
        nodegroup_470.links.new(mix_009_1.outputs[0], mix_003_3.inputs[0])
        #mix_008.Result -> mix_009_1.A
        nodegroup_470.links.new(mix_008.outputs[0], mix_009_1.inputs[2])
        #mix_002_2.Result -> mix_009_1.B
        nodegroup_470.links.new(mix_002_2.outputs[0], mix_009_1.inputs[3])
        #reroute_013.Output -> mix_009_1.Factor
        nodegroup_470.links.new(reroute_013.outputs[0], mix_009_1.inputs[0])
        #group_input_15.Use Complex Wetness -> reroute_013.Input
        nodegroup_470.links.new(group_input_15.outputs[10], reroute_013.inputs[0])
        #reroute_012_2.Output -> mix_008.Factor
        nodegroup_470.links.new(reroute_012_2.outputs[0], mix_008.inputs[0])
        #mix_5.Result -> mix_008.B
        nodegroup_470.links.new(mix_5.outputs[0], mix_008.inputs[3])
        #group_input_15.Control sharpness HMap -> math_014_3.Value
        nodegroup_470.links.new(group_input_15.outputs[11], math_014_3.inputs[0])
        #group_input_15.Height map -> reroute_009.Input
        nodegroup_470.links.new(group_input_15.outputs[12], reroute_009.inputs[0])
        #reroute_009.Output -> math_012_2.Value
        nodegroup_470.links.new(reroute_009.outputs[0], math_012_2.inputs[0])
        #group_input_15.Puddle height -> math_012_2.Value
        nodegroup_470.links.new(group_input_15.outputs[13], math_012_2.inputs[1])
        #group_input_15.Puddle generated strench -> math_009_2.Value
        nodegroup_470.links.new(group_input_15.outputs[14], math_009_2.inputs[0])
        #group_input_15.Puddle generated tex -> math_009_2.Value
        nodegroup_470.links.new(group_input_15.outputs[15], math_009_2.inputs[1])
        #group_input_15.Normal map rain -> reroute_002_3.Input
        nodegroup_470.links.new(group_input_15.outputs[18], reroute_002_3.inputs[0])
        #group_input_15.Rain Normal Strench -> reroute_011_2.Input
        nodegroup_470.links.new(group_input_15.outputs[17], reroute_011_2.inputs[0])
        #normal_map_002_1.Normal -> mix_001_1.A
        nodegroup_470.links.new(normal_map_002_1.outputs[0], mix_001_1.inputs[4])
        #reroute_014.Output -> clamp_003_2.Value
        nodegroup_470.links.new(reroute_014.outputs[0], clamp_003_2.inputs[0])
        #group_input_15.Rain Intensity -> reroute_014.Input
        nodegroup_470.links.new(group_input_15.outputs[16], reroute_014.inputs[0])
        return nodegroup_470

    nodegroup_470 = nodegroup_470_node_group()

    #initialize NodeGroup.471 node group
    def nodegroup_471_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.471")
        if existing is not None:
            return existing
        nodegroup_471 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.471")

        #initialize nodegroup_471 nodes
        #node Mix Shader.002
        mix_shader_002_4 = nodegroup_471.nodes.new("ShaderNodeMixShader")
        mix_shader_002_4.name = "Mix Shader.002"

        #node Group Output
        group_output_16 = nodegroup_471.nodes.new("NodeGroupOutput")
        group_output_16.name = "Group Output"
        group_output_16.is_active_output = True
        #nodegroup_471 outputs
        #output Shader
        compat.new_group_socket(nodegroup_471, 'OUTPUT', 'NodeSocketShader', "Shader", attribute_domain='POINT')



        #node Group.003
        group_003_1 = nodegroup_471.nodes.new("ShaderNodeGroup")
        group_003_1.label = "SSS Combiner WET"
        group_003_1.name = "Group.003"
        group_003_1.hide = True
        group_003_1.node_tree = nodegroup_467

        #node Group.006
        group_006_1 = nodegroup_471.nodes.new("ShaderNodeGroup")
        group_006_1.label = "Combine diffuse and detail"
        group_006_1.name = "Group.006"
        group_006_1.hide = True
        group_006_1.node_tree = nodegroup_468

        #node Mix.003
        mix_003_4 = nodegroup_471.nodes.new("ShaderNodeMix")
        mix_003_4.name = "Mix.003"
        mix_003_4.hide = True
        mix_003_4.blend_type = 'MIX'
        mix_003_4.clamp_factor = True
        mix_003_4.clamp_result = False
        mix_003_4.data_type = 'RGBA'
        mix_003_4.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_003_4.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_003_4.inputs[2].default_value = 0.0
        #B_Float
        mix_003_4.inputs[3].default_value = 0.0
        #A_Vector
        mix_003_4.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_003_4.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Group Input
        group_input_16 = nodegroup_471.nodes.new("NodeGroupInput")
        group_input_16.name = "Group Input"
        #nodegroup_471 inputs
        #input Use Frensel dry
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Use Frensel dry", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Frensel IOR dry
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Frensel IOR dry", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Frensel Normal map dry
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Frensel Normal map dry", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Enable SSS
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Enable SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Diffuse
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketColor', "Diffuse", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input Normal Map
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketVector', "Normal Map", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Use detail
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Use detail", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Detail for wetness SSS
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketColor', "Detail for wetness SSS", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input Bright det
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Bright det", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Contrast det
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Contrast det", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Roughness
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Roughness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Gloss
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Gloss", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Wetness
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Wetness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input use complex wetness
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "use complex wetness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input height map
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "height map", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input puddles height
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "puddles height", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input control sharpness hmap
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "control sharpness hmap", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input puddle generated strench
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "puddle generated strench", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input puddle generated tex
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "puddle generated tex", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Normal map rain
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketVector', "Normal map rain", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input rain intensity
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "rain intensity", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input rain normal strench
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "rain normal strench", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Diffuse for wetness ver SSS
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketColor', "Diffuse for wetness ver SSS", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input Selector SSS
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Selector SSS", default_value=1.0, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Scale SSS
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "Scale SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input IOR SSS
        compat.new_group_socket(nodegroup_471, 'INPUT', 'NodeSocketFloat', "IOR SSS", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group.007
        group_007_1 = nodegroup_471.nodes.new("ShaderNodeGroup")
        group_007_1.label = "Wetness TEST"
        group_007_1.name = "Group.007"
        group_007_1.node_tree = nodegroup_470


        #Set locations
        mix_shader_002_4.location = (1799.5799560546875, 104.52970886230469)
        group_output_16.location = (2221.7080078125, 101.73321533203125)
        group_003_1.location = (1474.6500244140625, -718.4761962890625)
        group_006_1.location = (-200.0, -860.0)
        mix_003_4.location = (400.0, -820.0)
        group_input_16.location = (-706.702880859375, -180.9803009033203)
        group_007_1.location = (960.258544921875, -165.6140594482422)

        #Set dimensions
        mix_shader_002_4.width, mix_shader_002_4.height = 140.0, 100.0
        group_output_16.width, group_output_16.height = 140.0, 100.0
        group_003_1.width, group_003_1.height = 140.0, 100.0
        group_006_1.width, group_006_1.height = 179.066162109375, 100.0
        mix_003_4.width, mix_003_4.height = 140.0, 100.0
        group_input_16.width, group_input_16.height = 253.1544189453125, 100.0
        group_007_1.width, group_007_1.height = 257.542236328125, 100.0

        #initialize nodegroup_471 links
        #group_007_1.BSDF -> group_003_1.Mixer with Shader
        nodegroup_471.links.new(group_007_1.outputs[0], group_003_1.inputs[0])
        #group_007_1.Wet Diffuse -> group_003_1.Diffuse for SSS
        nodegroup_471.links.new(group_007_1.outputs[1], group_003_1.inputs[1])
        #group_007_1.BSDF -> mix_shader_002_4.Shader
        nodegroup_471.links.new(group_007_1.outputs[0], mix_shader_002_4.inputs[1])
        #group_003_1.Combined Shader -> mix_shader_002_4.Shader
        nodegroup_471.links.new(group_003_1.outputs[0], mix_shader_002_4.inputs[2])
        #group_input_16.Normal Map -> group_003_1.Normal Map
        nodegroup_471.links.new(group_input_16.outputs[5], group_003_1.inputs[2])
        #group_input_16.Normal Map -> group_007_1.NormalMap
        nodegroup_471.links.new(group_input_16.outputs[5], group_007_1.inputs[7])
        #group_input_16.Selector SSS -> group_003_1.Selector
        nodegroup_471.links.new(group_input_16.outputs[23], group_003_1.inputs[3])
        #group_input_16.Wetness -> group_007_1.Wetness
        nodegroup_471.links.new(group_input_16.outputs[12], group_007_1.inputs[9])
        #group_input_16.IOR SSS -> group_003_1.IOR SSS
        nodegroup_471.links.new(group_input_16.outputs[25], group_003_1.inputs[5])
        #group_input_16.Scale SSS -> group_003_1.Scale SSS
        nodegroup_471.links.new(group_input_16.outputs[24], group_003_1.inputs[4])
        #group_input_16.Gloss -> group_007_1.Gloss
        nodegroup_471.links.new(group_input_16.outputs[11], group_007_1.inputs[8])
        #group_input_16.Roughness -> group_007_1.Roughness
        nodegroup_471.links.new(group_input_16.outputs[10], group_007_1.inputs[6])
        #group_input_16.Diffuse -> group_007_1.Diffuse
        nodegroup_471.links.new(group_input_16.outputs[4], group_007_1.inputs[4])
        #group_input_16.Enable SSS -> group_007_1.Enable SSS
        nodegroup_471.links.new(group_input_16.outputs[3], group_007_1.inputs[3])
        #group_input_16.Enable SSS -> mix_shader_002_4.Fac
        nodegroup_471.links.new(group_input_16.outputs[3], mix_shader_002_4.inputs[0])
        #mix_shader_002_4.Shader -> group_output_16.Shader
        nodegroup_471.links.new(mix_shader_002_4.outputs[0], group_output_16.inputs[0])
        #group_006_1.Combined texture -> mix_003_4.B
        nodegroup_471.links.new(group_006_1.outputs[0], mix_003_4.inputs[7])
        #group_input_16.Diffuse for wetness ver SSS -> mix_003_4.A
        nodegroup_471.links.new(group_input_16.outputs[22], mix_003_4.inputs[6])
        #group_input_16.Diffuse for wetness ver SSS -> group_006_1.Diffuse
        nodegroup_471.links.new(group_input_16.outputs[22], group_006_1.inputs[0])
        #group_input_16.Detail for wetness SSS -> group_006_1.RGB Detail
        nodegroup_471.links.new(group_input_16.outputs[7], group_006_1.inputs[1])
        #group_input_16.Bright det -> group_006_1.Bright
        nodegroup_471.links.new(group_input_16.outputs[8], group_006_1.inputs[2])
        #group_input_16.Contrast det -> group_006_1.Contrast
        nodegroup_471.links.new(group_input_16.outputs[9], group_006_1.inputs[3])
        #group_input_16.Use detail -> mix_003_4.Factor
        nodegroup_471.links.new(group_input_16.outputs[6], mix_003_4.inputs[0])
        #mix_003_4.Result -> group_007_1.Diffuse for wetness ver SSS
        nodegroup_471.links.new(mix_003_4.outputs[2], group_007_1.inputs[5])
        #group_input_16.Use Frensel dry -> group_007_1.Use Frensel
        nodegroup_471.links.new(group_input_16.outputs[0], group_007_1.inputs[0])
        #group_input_16.Frensel IOR dry -> group_007_1.Frensel IOR
        nodegroup_471.links.new(group_input_16.outputs[1], group_007_1.inputs[1])
        #group_input_16.Frensel Normal map dry -> group_007_1.Frensel Normal Map
        nodegroup_471.links.new(group_input_16.outputs[2], group_007_1.inputs[2])
        #group_input_16.Normal map rain -> group_007_1.Normal map rain
        nodegroup_471.links.new(group_input_16.outputs[19], group_007_1.inputs[18])
        #group_input_16.use complex wetness -> group_007_1.Use Complex Wetness
        nodegroup_471.links.new(group_input_16.outputs[13], group_007_1.inputs[10])
        #group_input_16.control sharpness hmap -> group_007_1.Control sharpness HMap
        nodegroup_471.links.new(group_input_16.outputs[16], group_007_1.inputs[11])
        #group_input_16.height map -> group_007_1.Height map
        nodegroup_471.links.new(group_input_16.outputs[14], group_007_1.inputs[12])
        #group_input_16.puddles height -> group_007_1.Puddle height
        nodegroup_471.links.new(group_input_16.outputs[15], group_007_1.inputs[13])
        #group_input_16.puddle generated strench -> group_007_1.Puddle generated strench
        nodegroup_471.links.new(group_input_16.outputs[17], group_007_1.inputs[14])
        #group_input_16.puddle generated tex -> group_007_1.Puddle generated tex
        nodegroup_471.links.new(group_input_16.outputs[18], group_007_1.inputs[15])
        #group_input_16.rain intensity -> group_007_1.Rain Intensity
        nodegroup_471.links.new(group_input_16.outputs[20], group_007_1.inputs[16])
        #group_input_16.rain normal strench -> group_007_1.Rain Normal Strench
        nodegroup_471.links.new(group_input_16.outputs[21], group_007_1.inputs[17])
        return nodegroup_471

    nodegroup_471 = nodegroup_471_node_group()

    #initialize S.T.A.L.K.E.R. Shading.036 node group
    def AdvancedShading_node_group():

        existing = bpy.data.node_groups.get("Base Shading")
        if existing is not None:
            return existing
        AdvancedShading = bpy.data.node_groups.new(type='ShaderNodeTree', name="Base Shading")

        #initialize AdvancedShading nodes
        #node Mix Shader
        mix_shader_1 = AdvancedShading.nodes.new("ShaderNodeMixShader")
        mix_shader_1.name = "Mix Shader"

        #node Reroute.013
        reroute_013_1 = AdvancedShading.nodes.new("NodeReroute")
        reroute_013_1.name = "Reroute.013"
        #node Group Output
        group_output_17 = AdvancedShading.nodes.new("NodeGroupOutput")
        group_output_17.name = "Group Output"
        group_output_17.is_active_output = True
        #AdvancedShading outputs
        #output Diffuse
        compat.new_group_socket(AdvancedShading, 'OUTPUT', 'NodeSocketColor', "Diffuse", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #output Normal map
        compat.new_group_socket(AdvancedShading, 'OUTPUT', 'NodeSocketVector', "Normal map", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Roughness
        compat.new_group_socket(AdvancedShading, 'OUTPUT', 'NodeSocketFloat', "Roughness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Gloss
        compat.new_group_socket(AdvancedShading, 'OUTPUT', 'NodeSocketFloat', "Gloss", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Shader
        compat.new_group_socket(AdvancedShading, 'OUTPUT', 'NodeSocketShader', "Shader", attribute_domain='POINT')



        #node Reroute.014
        reroute_014_1 = AdvancedShading.nodes.new("NodeReroute")
        reroute_014_1.name = "Reroute.014"
        #node Reroute.015
        reroute_015_1 = AdvancedShading.nodes.new("NodeReroute")
        reroute_015_1.name = "Reroute.015"
        #node Reroute.024
        reroute_024 = AdvancedShading.nodes.new("NodeReroute")
        reroute_024.name = "Reroute.024"
        #node Reroute.011
        reroute_011_3 = AdvancedShading.nodes.new("NodeReroute")
        reroute_011_3.name = "Reroute.011"
        #node Reroute.010
        reroute_010_3 = AdvancedShading.nodes.new("NodeReroute")
        reroute_010_3.name = "Reroute.010"
        #node Mix
        mix_6 = AdvancedShading.nodes.new("ShaderNodeMix")
        mix_6.label = "Select Gloss"
        mix_6.name = "Mix"
        mix_6.hide = True
        mix_6.blend_type = 'MIX'
        mix_6.clamp_factor = False
        mix_6.clamp_result = False
        mix_6.data_type = 'FLOAT'
        mix_6.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_6.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_6.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_6.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Group
        group_1 = AdvancedShading.nodes.new("ShaderNodeGroup")
        group_1.label = "Restore NormalMap and Gloss from _bump textures"
        group_1.name = "Group"
        group_1.hide = True
        group_1.node_tree = nodegroup_455

        #node Group.004
        group_004 = AdvancedShading.nodes.new("ShaderNodeGroup")
        group_004.label = "Restore NormalMap and Gloss from _bump textures"
        group_004.name = "Group.004"
        group_004.hide = True
        group_004.node_tree = nodegroup_456

        #node Group.005
        group_005 = AdvancedShading.nodes.new("ShaderNodeGroup")
        group_005.label = "Convert Normal Map DX to Normal Map OGL"
        group_005.name = "Group.005"
        group_005.hide = True
        group_005.node_tree = nodegroup_457

        #node Group.002
        group_002 = AdvancedShading.nodes.new("ShaderNodeGroup")
        group_002.label = "Convert Normal Map DX to Normal Map OGL"
        group_002.name = "Group.002"
        group_002.hide = True
        group_002.node_tree = nodegroup_458

        #node Reroute.016
        reroute_016 = AdvancedShading.nodes.new("NodeReroute")
        reroute_016.name = "Reroute.016"
        #node Reroute.020
        reroute_020 = AdvancedShading.nodes.new("NodeReroute")
        reroute_020.name = "Reroute.020"
        #node Reroute.017
        reroute_017 = AdvancedShading.nodes.new("NodeReroute")
        reroute_017.name = "Reroute.017"
        #node Reroute
        reroute_5 = AdvancedShading.nodes.new("NodeReroute")
        reroute_5.name = "Reroute"
        #node Reroute.002
        reroute_002_4 = AdvancedShading.nodes.new("NodeReroute")
        reroute_002_4.name = "Reroute.002"
        #node Mix.004
        mix_004_1 = AdvancedShading.nodes.new("ShaderNodeMix")
        mix_004_1.label = "Select Normal Map detail bump"
        mix_004_1.name = "Mix.004"
        mix_004_1.hide = True
        mix_004_1.blend_type = 'MIX'
        mix_004_1.clamp_factor = False
        mix_004_1.clamp_result = False
        mix_004_1.data_type = 'VECTOR'
        mix_004_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_004_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_004_1.inputs[2].default_value = 0.0
        #B_Float
        mix_004_1.inputs[3].default_value = 0.0

        #node Group.009
        group_009 = AdvancedShading.nodes.new("ShaderNodeGroup")
        group_009.label = "Selector detail bump"
        group_009.name = "Group.009"
        group_009.hide = True
        group_009.node_tree = nodegroup_459

        #node Mix.002
        mix_002_3 = AdvancedShading.nodes.new("ShaderNodeMix")
        mix_002_3.label = "Select Normal Map"
        mix_002_3.name = "Mix.002"
        mix_002_3.hide = True
        mix_002_3.blend_type = 'MIX'
        mix_002_3.clamp_factor = False
        mix_002_3.clamp_result = False
        mix_002_3.data_type = 'VECTOR'
        mix_002_3.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_002_3.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_002_3.inputs[2].default_value = 0.0
        #B_Float
        mix_002_3.inputs[3].default_value = 0.0

        #node Reroute.008
        reroute_008_3 = AdvancedShading.nodes.new("NodeReroute")
        reroute_008_3.name = "Reroute.008"
        #node Reroute.027
        reroute_027 = AdvancedShading.nodes.new("NodeReroute")
        reroute_027.name = "Reroute.027"
        #node Reroute.028
        reroute_028 = AdvancedShading.nodes.new("NodeReroute")
        reroute_028.name = "Reroute.028"
        #node Reroute.029
        reroute_029 = AdvancedShading.nodes.new("NodeReroute")
        reroute_029.name = "Reroute.029"
        #node Reroute.030
        reroute_030 = AdvancedShading.nodes.new("NodeReroute")
        reroute_030.name = "Reroute.030"
        #node Reroute.031
        reroute_031 = AdvancedShading.nodes.new("NodeReroute")
        reroute_031.name = "Reroute.031"
        #node Reroute.012
        reroute_012_3 = AdvancedShading.nodes.new("NodeReroute")
        reroute_012_3.name = "Reroute.012"
        #node Reroute.009
        reroute_009_1 = AdvancedShading.nodes.new("NodeReroute")
        reroute_009_1.name = "Reroute.009"
        #node Mix.005
        mix_005_1 = AdvancedShading.nodes.new("ShaderNodeMix")
        mix_005_1.label = "Select Gloss"
        mix_005_1.name = "Mix.005"
        mix_005_1.hide = True
        mix_005_1.blend_type = 'MIX'
        mix_005_1.clamp_factor = False
        mix_005_1.clamp_result = False
        mix_005_1.data_type = 'FLOAT'
        mix_005_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_005_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_005_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_005_1.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Map Range.001
        map_range_001_1 = AdvancedShading.nodes.new("ShaderNodeMapRange")
        map_range_001_1.label = "Selector Bump Type"
        map_range_001_1.name = "Map Range.001"
        map_range_001_1.hide = True
        map_range_001_1.clamp = False
        map_range_001_1.data_type = 'FLOAT'
        map_range_001_1.interpolation_type = 'SMOOTHSTEP'
        #From Min
        map_range_001_1.inputs[1].default_value = 1.0
        #From Max
        map_range_001_1.inputs[2].default_value = 2.0
        #To Min
        map_range_001_1.inputs[3].default_value = 0.0
        #To Max
        map_range_001_1.inputs[4].default_value = 1.0
        #Steps
        map_range_001_1.inputs[5].default_value = 4.0
        #Vector
        map_range_001_1.inputs[6].default_value = (0.0, 0.0, 0.0)
        #From_Min_FLOAT3
        map_range_001_1.inputs[7].default_value = (0.0, 0.0, 0.0)
        #From_Max_FLOAT3
        map_range_001_1.inputs[8].default_value = (1.0, 1.0, 1.0)
        #To_Min_FLOAT3
        map_range_001_1.inputs[9].default_value = (0.0, 0.0, 0.0)
        #To_Max_FLOAT3
        map_range_001_1.inputs[10].default_value = (1.0, 1.0, 1.0)
        #Steps_FLOAT3
        map_range_001_1.inputs[11].default_value = (4.0, 4.0, 4.0)

        #node Map Range.002
        map_range_002 = AdvancedShading.nodes.new("ShaderNodeMapRange")
        map_range_002.label = "Selector Bump Type"
        map_range_002.name = "Map Range.002"
        map_range_002.hide = True
        map_range_002.clamp = False
        map_range_002.data_type = 'FLOAT'
        map_range_002.interpolation_type = 'SMOOTHSTEP'
        #From Min
        map_range_002.inputs[1].default_value = 1.0
        #From Max
        map_range_002.inputs[2].default_value = 2.0
        #To Min
        map_range_002.inputs[3].default_value = 0.0
        #To Max
        map_range_002.inputs[4].default_value = 1.0
        #Steps
        map_range_002.inputs[5].default_value = 4.0
        #Vector
        map_range_002.inputs[6].default_value = (0.0, 0.0, 0.0)
        #From_Min_FLOAT3
        map_range_002.inputs[7].default_value = (0.0, 0.0, 0.0)
        #From_Max_FLOAT3
        map_range_002.inputs[8].default_value = (1.0, 1.0, 1.0)
        #To_Min_FLOAT3
        map_range_002.inputs[9].default_value = (0.0, 0.0, 0.0)
        #To_Max_FLOAT3
        map_range_002.inputs[10].default_value = (1.0, 1.0, 1.0)
        #Steps_FLOAT3
        map_range_002.inputs[11].default_value = (4.0, 4.0, 4.0)

        #node Mix.001
        mix_001_2 = AdvancedShading.nodes.new("ShaderNodeMix")
        mix_001_2.label = "Select HMap"
        mix_001_2.name = "Mix.001"
        mix_001_2.hide = True
        mix_001_2.blend_type = 'MIX'
        mix_001_2.clamp_factor = True
        mix_001_2.clamp_result = False
        mix_001_2.data_type = 'FLOAT'
        mix_001_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_001_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_001_2.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_001_2.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_001_2.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_001_2.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Reroute.001
        reroute_001_5 = AdvancedShading.nodes.new("NodeReroute")
        reroute_001_5.name = "Reroute.001"
        #node Reroute.021
        reroute_021 = AdvancedShading.nodes.new("NodeReroute")
        reroute_021.name = "Reroute.021"
        #node Reroute.019
        reroute_019 = AdvancedShading.nodes.new("NodeReroute")
        reroute_019.name = "Reroute.019"
        #node Reroute.018
        reroute_018 = AdvancedShading.nodes.new("NodeReroute")
        reroute_018.name = "Reroute.018"
        #node Reroute.004
        reroute_004_1 = AdvancedShading.nodes.new("NodeReroute")
        reroute_004_1.name = "Reroute.004"
        #node Group.001
        group_001_1 = AdvancedShading.nodes.new("ShaderNodeGroup")
        group_001_1.label = "Diffuse combiner"
        group_001_1.name = "Group.001"
        group_001_1.hide = True
        group_001_1.node_tree = nodegroup_466

        #node Group Input
        group_input_17 = AdvancedShading.nodes.new("NodeGroupInput")
        group_input_17.label = "Входная нода"
        group_input_17.name = "Group Input"
        #AdvancedShading inputs
        #input = Сделал theysani = 
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Сделал theysani = ", attribute_domain='POINT', hide_value=True)

        #input Диффуз текстура
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketColor', "Диффуз текстура", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input Доп. яркость диффуза
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Доп. яркость диффуза", default_value=0.0, min_value=-1.0, max_value=1.0, attribute_domain='POINT')

        #input Доп. контраст диффуза
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Доп. контраст диффуза", default_value=0.0, min_value=-1.0, max_value=1.0, attribute_domain='POINT')

        #input = 1 - нормали и глосс
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= 1 - нормали и глосс", attribute_domain='POINT', hide_value=True)

        #input = 2 - _bump и _bump#
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= 2 - _bump и _bump#", attribute_domain='POINT', hide_value=True)

        #input Выбор карт 1 или 2
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Выбор карт 1 или 2", default_value=2, min_value=1, max_value=2, attribute_domain='POINT')

        #input Глосс текстура
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Глосс текстура", default_value=0.5, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)

        #input Карта высот текстура
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Карта высот текстура", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Нормал мап текстура
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketVector', "Нормал мап текстура", default_value=(0.0, 0.0, 0.0), min_value=-10000.0, max_value=10000.0, attribute_domain='POINT', hide_value=True)

        #input RGB _bump текстура
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketColor', "RGB _bump текстура", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Alpha _bump текстура
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloat', "Alpha _bump текстура", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input RGB _bump# текстура
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketColor', "RGB _bump# текстура", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Alpha _bump# текстура
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloat', "Alpha _bump# текстура", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Сила нормали
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Сила нормали", default_value=1.0, min_value=0.0, max_value=10.0, attribute_domain='POINT')

        #input = Ставь 1 если DX нормаль и 0 если OGL
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Ставь 1 если DX нормаль и 0 если OGL", attribute_domain='POINT', hide_value=True)

        #input Переворот нормали
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Переворот нормали", default_value=1, min_value=0, max_value=1, attribute_domain='POINT')

        #input = Секция детейлов
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Секция детейлов", attribute_domain='POINT', hide_value=True)

        #input Использовать детейлы
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Использовать детейлы", default_value=0, min_value=0, max_value=1, attribute_domain='POINT')

        #input RGB Детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketColor', "RGB Детейла", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Alpha Детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloat', "Alpha Детейла", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Доп. яркость детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Доп. яркость детейла", default_value=0.0, min_value=-1.0, max_value=1.0, attribute_domain='POINT')

        #input Доп. контраст детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Доп. контраст детейла", default_value=0.0, min_value=-1.0, max_value=1.0, attribute_domain='POINT')

        #input Использовать детальный бамп
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Использовать детальный бамп", default_value=0, min_value=0, max_value=1, attribute_domain='POINT')

        #input Выбор карт 1 или 2 детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Выбор карт 1 или 2 детейла", default_value=1, min_value=1, max_value=2, attribute_domain='POINT')

        #input Глосс текстура детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Глосс текстура детейла", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Нормал мап текстура детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketVector', "Нормал мап текстура детейла", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input RGB _bump детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketColor', "RGB _bump детейла", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Alpha _bump детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloat', "Alpha _bump детейла", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input RGB _bump# детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketColor', "RGB _bump# детейла", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Сила нормали детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Сила нормали детейла", default_value=1.0, min_value=0.0, max_value=10.0, attribute_domain='POINT')

        #input = Ставь 1 если DX нормаль и 0 если OGL
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Ставь 1 если DX нормаль и 0 если OGL", attribute_domain='POINT', hide_value=True)

        #input Переворот нормали детейла
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Переворот нормали детейла", default_value=1, min_value=0, max_value=1, attribute_domain='POINT')

        #input = Секция тонких настроек
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Секция тонких настроек", attribute_domain='POINT', hide_value=True)

        #input = Для базовой текстуры
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Для базовой текстуры", attribute_domain='POINT', hide_value=True)

        #input Использовать Frensel
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Использовать Frensel", default_value=1, min_value=0, max_value=1, attribute_domain='POINT')

        #input Frensel IOR
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Frensel IOR", default_value=1.4500000476837158, min_value=0.0, max_value=10.0, attribute_domain='POINT')

        #input Frensel Normal Map
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Frensel Normal Map", default_value=1, min_value=0, max_value=1, attribute_domain='POINT')

        #input Алгоритм Roughness конвертера
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Алгоритм Roughness конвертера", default_value=1, min_value=1, max_value=3, attribute_domain='POINT')

        #input SQRT Roughness
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "SQRT Roughness", default_value=1, min_value=0, max_value=1, attribute_domain='POINT')

        #input Глянцевость отражения
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Глянцевость отражения", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input = Для детейлов
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Для детейлов", attribute_domain='POINT', hide_value=True)

        #input Алгоритм Roughness конвертера детейлы
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Алгоритм Roughness конвертера детейлы", default_value=1, min_value=1, max_value=3, attribute_domain='POINT')

        #input SQRT Roughness детейлы
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "SQRT Roughness детейлы", default_value=1, min_value=0, max_value=1, attribute_domain='POINT')

        #input Глянцевость отражения детейлы
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Глянцевость отражения детейлы", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input = Секция намокания
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Секция намокания", attribute_domain='POINT', hide_value=True)

        #input = Пользоваться с умом
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Пользоваться с умом", attribute_domain='POINT', hide_value=True)

        #input Включить намокание
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Включить намокание", default_value=0, min_value=0, max_value=1, attribute_domain='POINT')

        #input Сила накомания
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Сила накомания", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Исп. 'продвинутое' намокание
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Исп. 'продвинутое' намокание", default_value=0, min_value=0, max_value=1, attribute_domain='POINT')

        #input Намокание по хай мапе
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Намокание по хай мапе", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input 'Жесткость' хай мапы намокания
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "'Жесткость' хай мапы намокания", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Текстура луж (можно шум)
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloat', "Текстура луж (можно шум)", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Сила луж
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Сила луж", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Нормаль капелек дождя
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketVector', "Нормаль капелек дождя", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Интенсивность 'дождя'
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Интенсивность 'дождя'", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Сила нормали
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Сила нормали", default_value=1.0, min_value=0.0, max_value=10.0, attribute_domain='POINT')

        #input = Секция сабсурфейса
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Секция сабсурфейса", attribute_domain='POINT', hide_value=True)

        #input = Пользоваться с умом
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketImage', "= Пользоваться с умом", attribute_domain='POINT', hide_value=True)

        #input Сабсурфейс (1 - вкл, 0 - выкл)
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Сабсурфейс (1 - вкл, 0 - выкл)", default_value=0, min_value=0, max_value=1, attribute_domain='POINT')

        #input Диффуз для сабсурфейса
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketColor', "Диффуз для сабсурфейса", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Тип сабсурфейса
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketInt', "Тип сабсурфейса", default_value=1, min_value=1, max_value=3, attribute_domain='POINT')

        #input Сила сабсурфейса
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "Сила сабсурфейса", default_value=0.009999999776482582, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input IOR сабсурфейса
        compat.new_group_socket(AdvancedShading, 'INPUT', 'NodeSocketFloatFactor', "IOR сабсурфейса", default_value=1.4500000476837158, min_value=0.0, max_value=10.0, attribute_domain='POINT')



        #node Reroute.025
        reroute_025 = AdvancedShading.nodes.new("NodeReroute")
        reroute_025.name = "Reroute.025"
        #node Reroute.022
        reroute_022 = AdvancedShading.nodes.new("NodeReroute")
        reroute_022.name = "Reroute.022"
        #node Reroute.026
        reroute_026 = AdvancedShading.nodes.new("NodeReroute")
        reroute_026.name = "Reroute.026"
        #node Reroute.023
        reroute_023 = AdvancedShading.nodes.new("NodeReroute")
        reroute_023.name = "Reroute.023"
        #node Reroute.006
        reroute_006_3 = AdvancedShading.nodes.new("NodeReroute")
        reroute_006_3.name = "Reroute.006"
        #node Reroute.007
        reroute_007_3 = AdvancedShading.nodes.new("NodeReroute")
        reroute_007_3.name = "Reroute.007"
        #node Reroute.005
        reroute_005_1 = AdvancedShading.nodes.new("NodeReroute")
        reroute_005_1.name = "Reroute.005"
        #node Reroute.003
        reroute_003_3 = AdvancedShading.nodes.new("NodeReroute")
        reroute_003_3.name = "Reroute.003"
        #node Group.003
        group_003_2 = AdvancedShading.nodes.new("ShaderNodeGroup")
        group_003_2.label = "Base Shader"
        group_003_2.name = "Group.003"
        group_003_2.node_tree = nodegroup_464

        #node Group.010
        group_010 = AdvancedShading.nodes.new("ShaderNodeGroup")
        group_010.label = "Gloss combiner"
        group_010.name = "Group.010"
        group_010.node_tree = nodegroup_462

        #node Group.008
        group_008 = AdvancedShading.nodes.new("ShaderNodeGroup")
        group_008.label = "Wetness Shader"
        group_008.name = "Group.008"
        group_008.node_tree = nodegroup_471


        #Set locations
        mix_shader_1.location = (2005.6387939453125, 260.2648010253906)
        reroute_013_1.location = (220.0, 800.0)
        group_output_17.location = (2400.0, 820.0)
        reroute_014_1.location = (220.0, 780.0)
        reroute_015_1.location = (220.0, 760.0)
        reroute_024.location = (220.0, 740.0)
        reroute_011_3.location = (1260.0, -1080.0)
        reroute_010_3.location = (140.0, -780.0)
        mix_6.location = (-800.0, -240.0)
        group_1.location = (-2500.0, 240.0)
        group_004.location = (-2500.0, 40.0)
        group_005.location = (-2500.0, 80.0)
        group_002.location = (-2500.0, 280.0)
        reroute_016.location = (-180.0, 660.0)
        reroute_020.location = (-180.0, 640.0)
        reroute_017.location = (-180.0, 680.0)
        reroute_5.location = (-180.0, 620.0)
        reroute_002_4.location = (-180.0, 580.0)
        mix_004_1.location = (-1200.0, 140.0)
        group_009.location = (-440.0, 80.0)
        mix_002_3.location = (-1200.0, 220.0)
        reroute_008_3.location = (140.0, -800.0)
        reroute_027.location = (140.0, -860.0)
        reroute_028.location = (140.0, -880.0)
        reroute_029.location = (140.0, -900.0)
        reroute_030.location = (140.0, -920.0)
        reroute_031.location = (140.0, -940.0)
        reroute_012_3.location = (-3620.0, -860.0)
        reroute_009_1.location = (-3620.0, -840.0)
        mix_005_1.location = (-800.0, -300.0)
        map_range_001_1.location = (-2420.0, 320.0)
        map_range_002.location = (-2420.0, 120.0)
        mix_001_2.location = (-800.0, -60.0)
        reroute_001_5.location = (-2900.0, 580.0)
        reroute_021.location = (-2900.0, 600.0)
        reroute_019.location = (-2900.0, 620.0)
        reroute_018.location = (-2900.0, 640.0)
        reroute_004_1.location = (-3620.0, -1180.0)
        group_001_1.location = (-2420.0, 560.0)
        group_input_17.location = (-4180.0, 260.0)
        reroute_025.location = (-3620.0, -880.0)
        reroute_022.location = (-3620.0, -900.0)
        reroute_026.location = (140.0, -820.0)
        reroute_023.location = (140.0, -840.0)
        reroute_006_3.location = (140.0, -1040.0)
        reroute_007_3.location = (140.0, -1020.0)
        reroute_005_1.location = (140.0, -1060.0)
        reroute_003_3.location = (140.0, -1080.0)
        group_003_2.location = (1140.5906982421875, 547.3844604492188)
        group_010.location = (-520.0, -380.0)
        group_008.location = (1138.8348388671875, 147.0560302734375)

        #Set dimensions
        mix_shader_1.width, mix_shader_1.height = 140.0, 100.0
        reroute_013_1.width, reroute_013_1.height = 16.0, 100.0
        group_output_17.width, group_output_17.height = 140.0, 100.0
        reroute_014_1.width, reroute_014_1.height = 16.0, 100.0
        reroute_015_1.width, reroute_015_1.height = 16.0, 100.0
        reroute_024.width, reroute_024.height = 16.0, 100.0
        reroute_011_3.width, reroute_011_3.height = 16.0, 100.0
        reroute_010_3.width, reroute_010_3.height = 16.0, 100.0
        mix_6.width, mix_6.height = 140.0, 100.0
        group_1.width, group_1.height = 326.1759033203125, 100.0
        group_004.width, group_004.height = 326.1759033203125, 100.0
        group_005.width, group_005.height = 326.5218505859375, 100.0
        group_002.width, group_002.height = 330.5384521484375, 100.0
        reroute_016.width, reroute_016.height = 16.0, 100.0
        reroute_020.width, reroute_020.height = 16.0, 100.0
        reroute_017.width, reroute_017.height = 16.0, 100.0
        reroute_5.width, reroute_5.height = 16.0, 100.0
        reroute_002_4.width, reroute_002_4.height = 16.0, 100.0
        mix_004_1.width, mix_004_1.height = 203.3587646484375, 100.0
        group_009.width, group_009.height = 155.6304931640625, 100.0
        mix_002_3.width, mix_002_3.height = 203.378173828125, 100.0
        reroute_008_3.width, reroute_008_3.height = 16.0, 100.0
        reroute_027.width, reroute_027.height = 16.0, 100.0
        reroute_028.width, reroute_028.height = 16.0, 100.0
        reroute_029.width, reroute_029.height = 16.0, 100.0
        reroute_030.width, reroute_030.height = 16.0, 100.0
        reroute_031.width, reroute_031.height = 16.0, 100.0
        reroute_012_3.width, reroute_012_3.height = 16.0, 100.0
        reroute_009_1.width, reroute_009_1.height = 16.0, 100.0
        mix_005_1.width, mix_005_1.height = 140.0, 100.0
        map_range_001_1.width, map_range_001_1.height = 140.0, 100.0
        map_range_002.width, map_range_002.height = 140.0, 100.0
        mix_001_2.width, mix_001_2.height = 140.0, 100.0
        reroute_001_5.width, reroute_001_5.height = 16.0, 100.0
        reroute_021.width, reroute_021.height = 16.0, 100.0
        reroute_019.width, reroute_019.height = 16.0, 100.0
        reroute_018.width, reroute_018.height = 16.0, 100.0
        reroute_004_1.width, reroute_004_1.height = 16.0, 100.0
        group_001_1.width, group_001_1.height = 140.0, 100.0
        group_input_17.width, group_input_17.height = 327.7781982421875, 100.0
        reroute_025.width, reroute_025.height = 16.0, 100.0
        reroute_022.width, reroute_022.height = 16.0, 100.0
        reroute_026.width, reroute_026.height = 16.0, 100.0
        reroute_023.width, reroute_023.height = 16.0, 100.0
        reroute_006_3.width, reroute_006_3.height = 16.0, 100.0
        reroute_007_3.width, reroute_007_3.height = 16.0, 100.0
        reroute_005_1.width, reroute_005_1.height = 16.0, 100.0
        reroute_003_3.width, reroute_003_3.height = 16.0, 100.0
        group_003_2.width, group_003_2.height = 181.70947265625, 100.0
        group_010.width, group_010.height = 140.0, 100.0
        group_008.width, group_008.height = 263.747802734375, 100.0

        #initialize AdvancedShading links
        #group_input_17.Выбор карт 1 или 2 -> map_range_001_1.Value
        AdvancedShading.links.new(group_input_17.outputs[6], map_range_001_1.inputs[0])
        #map_range_001_1.Result -> mix_6.Factor
        AdvancedShading.links.new(map_range_001_1.outputs[0], mix_6.inputs[0])
        #group_1.Gloss from _bump R -> mix_6.B
        AdvancedShading.links.new(group_1.outputs[1], mix_6.inputs[7])
        #group_input_17.Alpha _bump текстура -> group_1.alpha from _bump
        AdvancedShading.links.new(group_input_17.outputs[11], group_1.inputs[1])
        #group_input_17.RGB _bump# текстура -> group_1._bump# texture
        AdvancedShading.links.new(group_input_17.outputs[12], group_1.inputs[2])
        #group_input_17.RGB _bump текстура -> group_1._bump texture
        AdvancedShading.links.new(group_input_17.outputs[10], group_1.inputs[0])
        #group_input_17.Переворот нормали -> group_1.Convert Y normal
        AdvancedShading.links.new(group_input_17.outputs[16], group_1.inputs[3])
        #group_input_17.Переворот нормали -> group_002.Convert Y normal
        AdvancedShading.links.new(group_input_17.outputs[16], group_002.inputs[1])
        #group_input_17.Нормал мап текстура -> group_002.Normal Map Texture
        AdvancedShading.links.new(group_input_17.outputs[9], group_002.inputs[0])
        #map_range_001_1.Result -> mix_002_3.Factor
        AdvancedShading.links.new(map_range_001_1.outputs[0], mix_002_3.inputs[0])
        #group_1.Normal Map Output -> mix_002_3.B
        AdvancedShading.links.new(group_1.outputs[0], mix_002_3.inputs[7])
        #group_002.Normal Map Output -> mix_002_3.A
        AdvancedShading.links.new(group_002.outputs[0], mix_002_3.inputs[6])
        #reroute_001_5.Output -> reroute_5.Input
        AdvancedShading.links.new(reroute_001_5.outputs[0], reroute_5.inputs[0])
        #group_input_17.Сабсурфейс (1 - вкл, 0 - выкл) -> reroute_001_5.Input
        AdvancedShading.links.new(group_input_17.outputs[59], reroute_001_5.inputs[0])
        #group_input_17.Глосс текстура -> mix_6.A
        AdvancedShading.links.new(group_input_17.outputs[7], mix_6.inputs[6])
        #map_range_002.Result -> mix_005_1.Factor
        AdvancedShading.links.new(map_range_002.outputs[0], mix_005_1.inputs[0])
        #group_004.Gloss from _bump R -> mix_005_1.B
        AdvancedShading.links.new(group_004.outputs[1], mix_005_1.inputs[7])
        #map_range_002.Result -> mix_004_1.Factor
        AdvancedShading.links.new(map_range_002.outputs[0], mix_004_1.inputs[0])
        #group_004.Normal Map Output -> mix_004_1.B
        AdvancedShading.links.new(group_004.outputs[0], mix_004_1.inputs[7])
        #group_005.Normal Map Output -> mix_004_1.A
        AdvancedShading.links.new(group_005.outputs[0], mix_004_1.inputs[6])
        #group_input_17.Выбор карт 1 или 2 детейла -> map_range_002.Value
        AdvancedShading.links.new(group_input_17.outputs[24], map_range_002.inputs[0])
        #group_input_17.Нормал мап текстура детейла -> group_005.Normal Map Texture
        AdvancedShading.links.new(group_input_17.outputs[26], group_005.inputs[0])
        #group_input_17.Переворот нормали детейла -> group_005.Convert Y normal
        AdvancedShading.links.new(group_input_17.outputs[32], group_005.inputs[1])
        #group_input_17.RGB _bump детейла -> group_004._bump texture
        AdvancedShading.links.new(group_input_17.outputs[27], group_004.inputs[0])
        #group_input_17.Alpha _bump детейла -> group_004.alpha from _bump
        AdvancedShading.links.new(group_input_17.outputs[28], group_004.inputs[1])
        #group_input_17.RGB _bump# детейла -> group_004._bump# texture
        AdvancedShading.links.new(group_input_17.outputs[29], group_004.inputs[2])
        #group_input_17.Переворот нормали детейла -> group_004.Convert Y normal
        AdvancedShading.links.new(group_input_17.outputs[32], group_004.inputs[3])
        #group_input_17.Глосс текстура детейла -> mix_005_1.A
        AdvancedShading.links.new(group_input_17.outputs[25], mix_005_1.inputs[6])
        #group_input_17.Использовать детейлы -> group_009.Enable detail
        AdvancedShading.links.new(group_input_17.outputs[18], group_009.inputs[4])
        #group_input_17.Использовать детальный бамп -> group_009.Enable detail bump
        AdvancedShading.links.new(group_input_17.outputs[23], group_009.inputs[5])
        #group_input_17.Использовать детальный бамп -> group_010.Use detail bump
        AdvancedShading.links.new(group_input_17.outputs[23], group_010.inputs[4])
        #group_input_17.Alpha Детейла -> group_010.Input gloss from det
        AdvancedShading.links.new(group_input_17.outputs[20], group_010.inputs[3])
        #group_input_17.Алгоритм Roughness конвертера детейлы -> group_010.Select formula
        AdvancedShading.links.new(group_input_17.outputs[42], group_010.inputs[8])
        #group_input_17.Глянцевость отражения детейлы -> group_010.Smoothness add detail
        AdvancedShading.links.new(group_input_17.outputs[44], group_010.inputs[10])
        #group_input_17.Глянцевость отражения -> group_010.Smoothess add base
        AdvancedShading.links.new(group_input_17.outputs[40], group_010.inputs[7])
        #group_input_17.SQRT Roughness -> group_010.Enable sqrt-rough
        AdvancedShading.links.new(group_input_17.outputs[39], group_010.inputs[6])
        #group_input_17.Алгоритм Roughness конвертера -> group_010.Select formula
        AdvancedShading.links.new(group_input_17.outputs[38], group_010.inputs[5])
        #group_input_17.SQRT Roughness детейлы -> group_010.Enable sqrt-rough
        AdvancedShading.links.new(group_input_17.outputs[43], group_010.inputs[9])
        #group_input_17.Использовать детейлы -> group_010.Use detail
        AdvancedShading.links.new(group_input_17.outputs[18], group_010.inputs[2])
        #group_input_17.Сила нормали -> group_009.Normal strench
        AdvancedShading.links.new(group_input_17.outputs[14], group_009.inputs[2])
        #group_input_17.Сила нормали детейла -> group_009.Normal detail strench
        AdvancedShading.links.new(group_input_17.outputs[30], group_009.inputs[3])
        #group_001_1.Result -> reroute_002_4.Input
        AdvancedShading.links.new(group_001_1.outputs[0], reroute_002_4.inputs[0])
        #mix_shader_1.Shader -> group_output_17.Shader
        AdvancedShading.links.new(mix_shader_1.outputs[0], group_output_17.inputs[4])
        #group_003_2.Shader -> mix_shader_1.Shader
        AdvancedShading.links.new(group_003_2.outputs[0], mix_shader_1.inputs[1])
        #group_input_17.IOR сабсурфейса -> reroute_003_3.Input
        AdvancedShading.links.new(group_input_17.outputs[63], reroute_003_3.inputs[0])
        #group_input_17.Сила сабсурфейса -> reroute_005_1.Input
        AdvancedShading.links.new(group_input_17.outputs[62], reroute_005_1.inputs[0])
        #group_input_17.Тип сабсурфейса -> reroute_006_3.Input
        AdvancedShading.links.new(group_input_17.outputs[61], reroute_006_3.inputs[0])
        #group_input_17.Диффуз для сабсурфейса -> reroute_007_3.Input
        AdvancedShading.links.new(group_input_17.outputs[60], reroute_007_3.inputs[0])
        #reroute_006_3.Output -> group_008.Selector SSS
        AdvancedShading.links.new(reroute_006_3.outputs[0], group_008.inputs[23])
        #reroute_005_1.Output -> group_008.Scale SSS
        AdvancedShading.links.new(reroute_005_1.outputs[0], group_008.inputs[24])
        #group_010.Gloss for wet -> group_008.Gloss
        AdvancedShading.links.new(group_010.outputs[1], group_008.inputs[11])
        #group_010.Roughness -> group_008.Roughness
        AdvancedShading.links.new(group_010.outputs[0], group_008.inputs[10])
        #reroute_002_4.Output -> group_008.Diffuse
        AdvancedShading.links.new(reroute_002_4.outputs[0], group_008.inputs[4])
        #reroute_007_3.Output -> group_008.Diffuse for wetness ver SSS
        AdvancedShading.links.new(reroute_007_3.outputs[0], group_008.inputs[22])
        #reroute_5.Output -> group_008.Enable SSS
        AdvancedShading.links.new(reroute_5.outputs[0], group_008.inputs[3])
        #reroute_006_3.Output -> group_003_2.Selector SSS
        AdvancedShading.links.new(reroute_006_3.outputs[0], group_003_2.inputs[8])
        #reroute_003_3.Output -> group_003_2.IOR SSS
        AdvancedShading.links.new(reroute_003_3.outputs[0], group_003_2.inputs[10])
        #reroute_005_1.Output -> group_003_2.Scale SSS
        AdvancedShading.links.new(reroute_005_1.outputs[0], group_003_2.inputs[9])
        #group_010.Roughness -> group_003_2.Roughness
        AdvancedShading.links.new(group_010.outputs[0], group_003_2.inputs[6])
        #reroute_002_4.Output -> group_003_2.Color
        AdvancedShading.links.new(reroute_002_4.outputs[0], group_003_2.inputs[4])
        #reroute_007_3.Output -> group_003_2.Diffuse for SSS
        AdvancedShading.links.new(reroute_007_3.outputs[0], group_003_2.inputs[7])
        #reroute_5.Output -> group_003_2.Enable SSS
        AdvancedShading.links.new(reroute_5.outputs[0], group_003_2.inputs[3])
        #group_input_17.Сила накомания -> reroute_009_1.Input
        AdvancedShading.links.new(group_input_17.outputs[48], reroute_009_1.inputs[0])
        #reroute_009_1.Output -> reroute_010_3.Input
        AdvancedShading.links.new(reroute_009_1.outputs[0], reroute_010_3.inputs[0])
        #group_009.Complete -> group_003_2.Normal Map
        AdvancedShading.links.new(group_009.outputs[0], group_003_2.inputs[5])
        #group_009.Complete -> group_008.Normal Map
        AdvancedShading.links.new(group_009.outputs[0], group_008.inputs[5])
        #group_input_17.Использовать детейлы -> group_008.Use detail
        AdvancedShading.links.new(group_input_17.outputs[18], group_008.inputs[6])
        #group_input_17.Доп. яркость детейла -> group_008.Bright det
        AdvancedShading.links.new(group_input_17.outputs[21], group_008.inputs[8])
        #group_input_17.Доп. контраст детейла -> group_008.Contrast det
        AdvancedShading.links.new(group_input_17.outputs[22], group_008.inputs[9])
        #group_input_17.RGB Детейла -> group_008.Detail for wetness SSS
        AdvancedShading.links.new(group_input_17.outputs[19], group_008.inputs[7])
        #group_008.Shader -> mix_shader_1.Shader
        AdvancedShading.links.new(group_008.outputs[0], mix_shader_1.inputs[2])
        #group_input_17.Включить намокание -> reroute_004_1.Input
        AdvancedShading.links.new(group_input_17.outputs[47], reroute_004_1.inputs[0])
        #reroute_011_3.Output -> mix_shader_1.Fac
        AdvancedShading.links.new(reroute_011_3.outputs[0], mix_shader_1.inputs[0])
        #reroute_004_1.Output -> reroute_011_3.Input
        AdvancedShading.links.new(reroute_004_1.outputs[0], reroute_011_3.inputs[0])
        #group_input_17.Исп. 'продвинутое' намокание -> reroute_012_3.Input
        AdvancedShading.links.new(group_input_17.outputs[49], reroute_012_3.inputs[0])
        #reroute_003_3.Output -> group_008.IOR SSS
        AdvancedShading.links.new(reroute_003_3.outputs[0], group_008.inputs[25])
        #reroute_012_3.Output -> reroute_008_3.Input
        AdvancedShading.links.new(reroute_012_3.outputs[0], reroute_008_3.inputs[0])
        #reroute_018.Output -> reroute_017.Input
        AdvancedShading.links.new(reroute_018.outputs[0], reroute_017.inputs[0])
        #group_input_17.Использовать Frensel -> reroute_018.Input
        AdvancedShading.links.new(group_input_17.outputs[35], reroute_018.inputs[0])
        #reroute_017.Output -> group_003_2.Use Frensel
        AdvancedShading.links.new(reroute_017.outputs[0], group_003_2.inputs[0])
        #reroute_016.Output -> group_003_2.Frensel IOR
        AdvancedShading.links.new(reroute_016.outputs[0], group_003_2.inputs[1])
        #reroute_019.Output -> reroute_016.Input
        AdvancedShading.links.new(reroute_019.outputs[0], reroute_016.inputs[0])
        #group_input_17.Frensel IOR -> reroute_019.Input
        AdvancedShading.links.new(group_input_17.outputs[36], reroute_019.inputs[0])
        #reroute_020.Output -> group_003_2.Frensel NormalMap
        AdvancedShading.links.new(reroute_020.outputs[0], group_003_2.inputs[2])
        #reroute_021.Output -> reroute_020.Input
        AdvancedShading.links.new(reroute_021.outputs[0], reroute_020.inputs[0])
        #group_input_17.Frensel Normal Map -> reroute_021.Input
        AdvancedShading.links.new(group_input_17.outputs[37], reroute_021.inputs[0])
        #group_input_17.'Жесткость' хай мапы намокания -> reroute_022.Input
        AdvancedShading.links.new(group_input_17.outputs[51], reroute_022.inputs[0])
        #reroute_022.Output -> reroute_023.Input
        AdvancedShading.links.new(reroute_022.outputs[0], reroute_023.inputs[0])
        #reroute_017.Output -> group_008.Use Frensel dry
        AdvancedShading.links.new(reroute_017.outputs[0], group_008.inputs[0])
        #reroute_016.Output -> group_008.Frensel IOR dry
        AdvancedShading.links.new(reroute_016.outputs[0], group_008.inputs[1])
        #reroute_020.Output -> group_008.Frensel Normal map dry
        AdvancedShading.links.new(reroute_020.outputs[0], group_008.inputs[2])
        #reroute_010_3.Output -> group_008.Wetness
        AdvancedShading.links.new(reroute_010_3.outputs[0], group_008.inputs[12])
        #group_input_17.Использовать детейлы -> group_001_1.Enable detail
        AdvancedShading.links.new(group_input_17.outputs[18], group_001_1.inputs[3])
        #group_input_17.Доп. контраст детейла -> group_001_1.Contrast
        AdvancedShading.links.new(group_input_17.outputs[22], group_001_1.inputs[6])
        #group_input_17.Доп. яркость детейла -> group_001_1.Bright
        AdvancedShading.links.new(group_input_17.outputs[21], group_001_1.inputs[5])
        #group_input_17.Диффуз текстура -> group_001_1.Diffuse
        AdvancedShading.links.new(group_input_17.outputs[1], group_001_1.inputs[0])
        #group_input_17.RGB Детейла -> group_001_1.RGB Detail
        AdvancedShading.links.new(group_input_17.outputs[19], group_001_1.inputs[4])
        #group_input_17.Доп. яркость диффуза -> group_001_1.Bright diffuse
        AdvancedShading.links.new(group_input_17.outputs[2], group_001_1.inputs[1])
        #group_input_17.Доп. контраст диффуза -> group_001_1.Contrast diffuse
        AdvancedShading.links.new(group_input_17.outputs[3], group_001_1.inputs[2])
        #group_1.Gloss from _bump R -> mix_6.B
        AdvancedShading.links.new(group_1.outputs[1], mix_6.inputs[3])
        #group_input_17.Глосс текстура -> mix_6.A
        AdvancedShading.links.new(group_input_17.outputs[7], mix_6.inputs[2])
        #group_004.Gloss from _bump R -> mix_005_1.B
        AdvancedShading.links.new(group_004.outputs[1], mix_005_1.inputs[3])
        #group_input_17.Глосс текстура детейла -> mix_005_1.A
        AdvancedShading.links.new(group_input_17.outputs[25], mix_005_1.inputs[2])
        #mix_6.Result -> group_010.Input gloss base
        AdvancedShading.links.new(mix_6.outputs[0], group_010.inputs[0])
        #mix_005_1.Result -> group_010.Input gloss from det bump
        AdvancedShading.links.new(mix_005_1.outputs[0], group_010.inputs[1])
        #group_005.Normal Map Output -> mix_004_1.A
        AdvancedShading.links.new(group_005.outputs[0], mix_004_1.inputs[4])
        #group_004.Normal Map Output -> mix_004_1.B
        AdvancedShading.links.new(group_004.outputs[0], mix_004_1.inputs[5])
        #mix_004_1.Result -> group_009.Detail bump normal map
        AdvancedShading.links.new(mix_004_1.outputs[1], group_009.inputs[1])
        #group_1.Normal Map Output -> mix_002_3.B
        AdvancedShading.links.new(group_1.outputs[0], mix_002_3.inputs[5])
        #group_002.Normal Map Output -> mix_002_3.A
        AdvancedShading.links.new(group_002.outputs[0], mix_002_3.inputs[4])
        #mix_002_3.Result -> group_009.Base normal map
        AdvancedShading.links.new(mix_002_3.outputs[1], group_009.inputs[0])
        #reroute_002_4.Output -> reroute_013_1.Input
        AdvancedShading.links.new(reroute_002_4.outputs[0], reroute_013_1.inputs[0])
        #reroute_013_1.Output -> group_output_17.Diffuse
        AdvancedShading.links.new(reroute_013_1.outputs[0], group_output_17.inputs[0])
        #reroute_014_1.Output -> group_output_17.Normal map
        AdvancedShading.links.new(reroute_014_1.outputs[0], group_output_17.inputs[1])
        #group_010.Roughness -> reroute_015_1.Input
        AdvancedShading.links.new(group_010.outputs[0], reroute_015_1.inputs[0])
        #group_010.Gloss for wet -> reroute_024.Input
        AdvancedShading.links.new(group_010.outputs[1], reroute_024.inputs[0])
        #reroute_015_1.Output -> group_output_17.Roughness
        AdvancedShading.links.new(reroute_015_1.outputs[0], group_output_17.inputs[2])
        #reroute_024.Output -> group_output_17.Gloss
        AdvancedShading.links.new(reroute_024.outputs[0], group_output_17.inputs[3])
        #group_input_17.Намокание по хай мапе -> reroute_025.Input
        AdvancedShading.links.new(group_input_17.outputs[50], reroute_025.inputs[0])
        #reroute_025.Output -> reroute_026.Input
        AdvancedShading.links.new(reroute_025.outputs[0], reroute_026.inputs[0])
        #mix_002_3.Result -> reroute_014_1.Input
        AdvancedShading.links.new(mix_002_3.outputs[1], reroute_014_1.inputs[0])
        #reroute_008_3.Output -> group_008.use complex wetness
        AdvancedShading.links.new(reroute_008_3.outputs[0], group_008.inputs[13])
        #reroute_023.Output -> group_008.control sharpness hmap
        AdvancedShading.links.new(reroute_023.outputs[0], group_008.inputs[16])
        #reroute_026.Output -> group_008.puddles height
        AdvancedShading.links.new(reroute_026.outputs[0], group_008.inputs[15])
        #reroute_027.Output -> group_008.puddle generated strench
        AdvancedShading.links.new(reroute_027.outputs[0], group_008.inputs[17])
        #reroute_028.Output -> group_008.puddle generated tex
        AdvancedShading.links.new(reroute_028.outputs[0], group_008.inputs[18])
        #reroute_029.Output -> group_008.Normal map rain
        AdvancedShading.links.new(reroute_029.outputs[0], group_008.inputs[19])
        #reroute_030.Output -> group_008.rain intensity
        AdvancedShading.links.new(reroute_030.outputs[0], group_008.inputs[20])
        #reroute_031.Output -> group_008.rain normal strench
        AdvancedShading.links.new(reroute_031.outputs[0], group_008.inputs[21])
        #group_input_17.Сила луж -> reroute_027.Input
        AdvancedShading.links.new(group_input_17.outputs[53], reroute_027.inputs[0])
        #group_input_17.Текстура луж (можно шум) -> reroute_028.Input
        AdvancedShading.links.new(group_input_17.outputs[52], reroute_028.inputs[0])
        #group_input_17.Нормаль капелек дождя -> reroute_029.Input
        AdvancedShading.links.new(group_input_17.outputs[54], reroute_029.inputs[0])
        #group_input_17.Интенсивность 'дождя' -> reroute_030.Input
        AdvancedShading.links.new(group_input_17.outputs[55], reroute_030.inputs[0])
        #group_input_17.Сила нормали -> reroute_031.Input
        AdvancedShading.links.new(group_input_17.outputs[56], reroute_031.inputs[0])
        #group_input_17.Alpha _bump# текстура -> mix_001_2.B
        AdvancedShading.links.new(group_input_17.outputs[13], mix_001_2.inputs[3])
        #group_input_17.Карта высот текстура -> mix_001_2.A
        AdvancedShading.links.new(group_input_17.outputs[8], mix_001_2.inputs[2])
        #map_range_001_1.Result -> mix_001_2.Factor
        AdvancedShading.links.new(map_range_001_1.outputs[0], mix_001_2.inputs[0])
        #mix_001_2.Result -> group_008.height map
        AdvancedShading.links.new(mix_001_2.outputs[0], group_008.inputs[14])
        return AdvancedShading

    AdvancedShading = AdvancedShading_node_group()
    compat.cleanup_disabled_links(AdvancedShading)
    return AdvancedShading
