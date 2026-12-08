# Auto-ported from STALKERShading 3.7 (terrain_shading.py) for Blender 4.x / 5.x compatibility
import bpy
from . import compat


TERRAIN_GROUP_NAME = "Terrain Shading"


def get_terrain_shading_group():
    """Return (or create once) the Blender 4/5-compatible STALKER Terrain Shading node group."""
    existing = bpy.data.node_groups.get(TERRAIN_GROUP_NAME)
    if existing is not None:
        return existing

    #initialize NodeGroup node group
    def nodegroup_node_group():

        existing = bpy.data.node_groups.get("LAS_Terrain_MaskNorm")
        if existing is not None:
            return existing
        nodegroup = bpy.data.node_groups.new(type='ShaderNodeTree', name="LAS_Terrain_MaskNorm")

        #initialize nodegroup nodes
        #node Math.002
        math_002 = nodegroup.nodes.new("ShaderNodeMath")
        math_002.name = "Math.002"
        math_002.operation = 'MULTIPLY'
        math_002.use_clamp = False
        #Value_001
        math_002.inputs[1].default_value = 1.0
        #Value_002
        math_002.inputs[2].default_value = 0.5

        #node Math
        math = nodegroup.nodes.new("ShaderNodeMath")
        math.name = "Math"
        math.operation = 'MULTIPLY'
        math.use_clamp = False
        #Value_001
        math.inputs[1].default_value = 1.0
        #Value_002
        math.inputs[2].default_value = 0.5

        #node Separate Color
        separate_color = nodegroup.nodes.new("ShaderNodeSeparateColor")
        separate_color.name = "Separate Color"
        separate_color.mode = 'RGB'

        #node Math.001
        math_001 = nodegroup.nodes.new("ShaderNodeMath")
        math_001.name = "Math.001"
        math_001.operation = 'MULTIPLY'
        math_001.use_clamp = False
        #Value_001
        math_001.inputs[1].default_value = 1.0
        #Value_002
        math_001.inputs[2].default_value = 0.5

        #node Math.004
        math_004 = nodegroup.nodes.new("ShaderNodeMath")
        math_004.name = "Math.004"
        math_004.operation = 'ADD'
        math_004.use_clamp = False
        #Value_002
        math_004.inputs[2].default_value = 0.5

        #node Math.003
        math_003 = nodegroup.nodes.new("ShaderNodeMath")
        math_003.name = "Math.003"
        math_003.operation = 'MULTIPLY'
        math_003.use_clamp = False
        #Value_001
        math_003.inputs[1].default_value = 1.0
        #Value_002
        math_003.inputs[2].default_value = 0.5

        #node Math.005
        math_005 = nodegroup.nodes.new("ShaderNodeMath")
        math_005.name = "Math.005"
        math_005.operation = 'ADD'
        math_005.use_clamp = False
        #Value_002
        math_005.inputs[2].default_value = 0.5

        #node Group Input
        group_input = nodegroup.nodes.new("NodeGroupInput")
        group_input.name = "Group Input"
        #nodegroup inputs
        #input RGB mask
        compat.new_group_socket(nodegroup, 'INPUT', 'NodeSocketColor', "RGB mask", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input A mask
        compat.new_group_socket(nodegroup, 'INPUT', 'NodeSocketFloat', "A mask", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')



        #node Reroute
        reroute = nodegroup.nodes.new("NodeReroute")
        reroute.name = "Reroute"
        #node Math.006
        math_006 = nodegroup.nodes.new("ShaderNodeMath")
        math_006.name = "Math.006"
        math_006.operation = 'ADD'
        math_006.use_clamp = False
        #Value_002
        math_006.inputs[2].default_value = 0.5

        #node Math.008
        math_008 = nodegroup.nodes.new("ShaderNodeMath")
        math_008.name = "Math.008"
        math_008.operation = 'DIVIDE'
        math_008.use_clamp = False
        #Value_002
        math_008.inputs[2].default_value = 0.5

        #node Math.007
        math_007 = nodegroup.nodes.new("ShaderNodeMath")
        math_007.name = "Math.007"
        math_007.operation = 'DIVIDE'
        math_007.use_clamp = False
        #Value_002
        math_007.inputs[2].default_value = 0.5

        #node Group Output
        group_output = nodegroup.nodes.new("NodeGroupOutput")
        group_output.name = "Group Output"
        group_output.is_active_output = True
        #nodegroup outputs
        #output R
        compat.new_group_socket(nodegroup, 'OUTPUT', 'NodeSocketFloat', "R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output G
        compat.new_group_socket(nodegroup, 'OUTPUT', 'NodeSocketFloat', "G", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output B
        compat.new_group_socket(nodegroup, 'OUTPUT', 'NodeSocketFloat', "B", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output A
        compat.new_group_socket(nodegroup, 'OUTPUT', 'NodeSocketFloat', "A", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Math.009
        math_009 = nodegroup.nodes.new("ShaderNodeMath")
        math_009.name = "Math.009"
        math_009.operation = 'DIVIDE'
        math_009.use_clamp = False
        #Value_002
        math_009.inputs[2].default_value = 0.5

        #node Reroute.001
        reroute_001 = nodegroup.nodes.new("NodeReroute")
        reroute_001.name = "Reroute.001"
        #node Math.010
        math_010 = nodegroup.nodes.new("ShaderNodeMath")
        math_010.name = "Math.010"
        math_010.operation = 'DIVIDE'
        math_010.use_clamp = False
        #Value_002
        math_010.inputs[2].default_value = 0.5

        #node Reroute.003
        reroute_003 = nodegroup.nodes.new("NodeReroute")
        reroute_003.name = "Reroute.003"
        #node Reroute.004
        reroute_004 = nodegroup.nodes.new("NodeReroute")
        reroute_004.name = "Reroute.004"
        #node Reroute.002
        reroute_002 = nodegroup.nodes.new("NodeReroute")
        reroute_002.name = "Reroute.002"
        #node Separate Color.001
        separate_color_001 = nodegroup.nodes.new("ShaderNodeSeparateColor")
        separate_color_001.name = "Separate Color.001"
        separate_color_001.mode = 'RGB'


        #Set locations
        math_002.location = (-220.0, -180.0)
        math.location = (-220.0, 140.0)
        separate_color.location = (-520.0, 100.0)
        math_001.location = (-220.0, -20.0)
        math_004.location = (-40.0, 80.0)
        math_003.location = (-220.0, -340.0)
        math_005.location = (160.0, -80.0)
        group_input.location = (-780.0, 0.0)
        reroute.location = (-520.0, 160.0)
        math_006.location = (340.0, -240.0)
        math_008.location = (760.0, 160.0)
        math_007.location = (760.0, 320.0)
        group_output.location = (1324.752197265625, 34.034400939941406)
        math_009.location = (760.0, 0.0)
        reroute_001.location = (-380.0, -60.0)
        math_010.location = (760.0, -160.0)
        reroute_003.location = (-220.0, -520.0)
        reroute_004.location = (560.0, -520.0)
        reroute_002.location = (560.0, -300.0)
        separate_color_001.location = (420.0, 300.0)

        #Set dimensions
        math_002.width, math_002.height = 140.0, 100.0
        math.width, math.height = 140.0, 100.0
        separate_color.width, separate_color.height = 140.0, 100.0
        math_001.width, math_001.height = 140.0, 100.0
        math_004.width, math_004.height = 140.0, 100.0
        math_003.width, math_003.height = 140.0, 100.0
        math_005.width, math_005.height = 140.0, 100.0
        group_input.width, group_input.height = 140.0, 100.0
        reroute.width, reroute.height = 16.0, 100.0
        math_006.width, math_006.height = 140.0, 100.0
        math_008.width, math_008.height = 140.0, 100.0
        math_007.width, math_007.height = 140.0, 100.0
        group_output.width, group_output.height = 140.0, 100.0
        math_009.width, math_009.height = 140.0, 100.0
        reroute_001.width, reroute_001.height = 16.0, 100.0
        math_010.width, math_010.height = 140.0, 100.0
        reroute_003.width, reroute_003.height = 16.0, 100.0
        reroute_004.width, reroute_004.height = 16.0, 100.0
        reroute_002.width, reroute_002.height = 16.0, 100.0
        separate_color_001.width, separate_color_001.height = 140.0, 100.0

        #initialize nodegroup links
        #group_input.RGB mask -> separate_color.Color
        nodegroup.links.new(group_input.outputs[0], separate_color.inputs[0])
        #separate_color.Red -> math.Value
        nodegroup.links.new(separate_color.outputs[0], math.inputs[0])
        #separate_color.Green -> math_001.Value
        nodegroup.links.new(separate_color.outputs[1], math_001.inputs[0])
        #separate_color.Blue -> math_002.Value
        nodegroup.links.new(separate_color.outputs[2], math_002.inputs[0])
        #reroute_001.Output -> math_003.Value
        nodegroup.links.new(reroute_001.outputs[0], math_003.inputs[0])
        #math.Value -> math_004.Value
        nodegroup.links.new(math.outputs[0], math_004.inputs[0])
        #math_001.Value -> math_004.Value
        nodegroup.links.new(math_001.outputs[0], math_004.inputs[1])
        #math_004.Value -> math_005.Value
        nodegroup.links.new(math_004.outputs[0], math_005.inputs[0])
        #math_002.Value -> math_005.Value
        nodegroup.links.new(math_002.outputs[0], math_005.inputs[1])
        #math_003.Value -> math_006.Value
        nodegroup.links.new(math_003.outputs[0], math_006.inputs[1])
        #math_005.Value -> math_006.Value
        nodegroup.links.new(math_005.outputs[0], math_006.inputs[0])
        #reroute.Output -> separate_color_001.Color
        nodegroup.links.new(reroute.outputs[0], separate_color_001.inputs[0])
        #group_input.RGB mask -> reroute.Input
        nodegroup.links.new(group_input.outputs[0], reroute.inputs[0])
        #group_input.A mask -> reroute_001.Input
        nodegroup.links.new(group_input.outputs[1], reroute_001.inputs[0])
        #separate_color_001.Red -> math_007.Value
        nodegroup.links.new(separate_color_001.outputs[0], math_007.inputs[0])
        #separate_color_001.Green -> math_008.Value
        nodegroup.links.new(separate_color_001.outputs[1], math_008.inputs[0])
        #separate_color_001.Blue -> math_009.Value
        nodegroup.links.new(separate_color_001.outputs[2], math_009.inputs[0])
        #reroute_002.Output -> math_007.Value
        nodegroup.links.new(reroute_002.outputs[0], math_007.inputs[1])
        #math_006.Value -> reroute_002.Input
        nodegroup.links.new(math_006.outputs[0], reroute_002.inputs[0])
        #reroute_002.Output -> math_008.Value
        nodegroup.links.new(reroute_002.outputs[0], math_008.inputs[1])
        #reroute_002.Output -> math_009.Value
        nodegroup.links.new(reroute_002.outputs[0], math_009.inputs[1])
        #math_007.Value -> group_output.R
        nodegroup.links.new(math_007.outputs[0], group_output.inputs[0])
        #math_008.Value -> group_output.G
        nodegroup.links.new(math_008.outputs[0], group_output.inputs[1])
        #math_009.Value -> group_output.B
        nodegroup.links.new(math_009.outputs[0], group_output.inputs[2])
        #reroute_002.Output -> math_010.Value
        nodegroup.links.new(reroute_002.outputs[0], math_010.inputs[1])
        #reroute_001.Output -> reroute_003.Input
        nodegroup.links.new(reroute_001.outputs[0], reroute_003.inputs[0])
        #reroute_003.Output -> reroute_004.Input
        nodegroup.links.new(reroute_003.outputs[0], reroute_004.inputs[0])
        #reroute_004.Output -> math_010.Value
        nodegroup.links.new(reroute_004.outputs[0], math_010.inputs[0])
        #math_010.Value -> group_output.A
        nodegroup.links.new(math_010.outputs[0], group_output.inputs[3])
        return nodegroup

    nodegroup = nodegroup_node_group()

    #initialize NodeGroup.002 node group
    def nodegroup_002_node_group():

        existing = bpy.data.node_groups.get("LAS_Terrain_ColorMul")
        if existing is not None:
            return existing
        nodegroup_002 = bpy.data.node_groups.new(type='ShaderNodeTree', name="LAS_Terrain_ColorMul")

        #initialize nodegroup_002 nodes
        #node Math.026
        math_026 = nodegroup_002.nodes.new("ShaderNodeMath")
        math_026.name = "Math.026"
        math_026.operation = 'MULTIPLY'
        math_026.use_clamp = False
        #Value_002
        math_026.inputs[2].default_value = 0.5

        #node Math.025
        math_025 = nodegroup_002.nodes.new("ShaderNodeMath")
        math_025.name = "Math.025"
        math_025.operation = 'MULTIPLY'
        math_025.use_clamp = False
        #Value_002
        math_025.inputs[2].default_value = 0.5

        #node Math.024
        math_024 = nodegroup_002.nodes.new("ShaderNodeMath")
        math_024.name = "Math.024"
        math_024.operation = 'MULTIPLY'
        math_024.use_clamp = False
        #Value_002
        math_024.inputs[2].default_value = 0.5

        #node Combine Color.005
        combine_color_005 = nodegroup_002.nodes.new("ShaderNodeCombineColor")
        combine_color_005.name = "Combine Color.005"
        combine_color_005.mode = 'RGB'

        #node Group Output
        group_output_1 = nodegroup_002.nodes.new("NodeGroupOutput")
        group_output_1.name = "Group Output"
        group_output_1.is_active_output = True
        #nodegroup_002 outputs
        #output Color
        compat.new_group_socket(nodegroup_002, 'OUTPUT', 'NodeSocketColor', "Color", default_value=(0.0, 0.0, 0.0, 0.0), attribute_domain='POINT')



        #node Group Input
        group_input_1 = nodegroup_002.nodes.new("NodeGroupInput")
        group_input_1.name = "Group Input"
        #nodegroup_002 inputs
        #input Mul
        compat.new_group_socket(nodegroup_002, 'INPUT', 'NodeSocketFloat', "Mul", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')

        #input Mask
        compat.new_group_socket(nodegroup_002, 'INPUT', 'NodeSocketColor', "Mask", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')



        #node Separate Color.009
        separate_color_009 = nodegroup_002.nodes.new("ShaderNodeSeparateColor")
        separate_color_009.name = "Separate Color.009"
        separate_color_009.mode = 'RGB'

        #node Reroute
        reroute_1 = nodegroup_002.nodes.new("NodeReroute")
        reroute_1.name = "Reroute"
        #node Reroute.001
        reroute_001_1 = nodegroup_002.nodes.new("NodeReroute")
        reroute_001_1.name = "Reroute.001"

        #Set locations
        math_026.location = (80.0, -160.0)
        math_025.location = (80.0, 0.0)
        math_024.location = (80.0, 160.0)
        combine_color_005.location = (380.0, 80.0)
        group_output_1.location = (540.0, 80.0)
        group_input_1.location = (-620.0, 60.0)
        separate_color_009.location = (-380.0, -60.0)
        reroute_1.location = (-240.0, -40.0)
        reroute_001_1.location = (-360.0, -40.0)

        #Set dimensions
        math_026.width, math_026.height = 140.0, 100.0
        math_025.width, math_025.height = 140.0, 100.0
        math_024.width, math_024.height = 140.0, 100.0
        combine_color_005.width, combine_color_005.height = 140.0, 100.0
        group_output_1.width, group_output_1.height = 140.0, 100.0
        group_input_1.width, group_input_1.height = 140.0, 100.0
        separate_color_009.width, separate_color_009.height = 140.0, 100.0
        reroute_1.width, reroute_1.height = 16.0, 100.0
        reroute_001_1.width, reroute_001_1.height = 16.0, 100.0

        #initialize nodegroup_002 links
        #separate_color_009.Blue -> math_026.Value
        nodegroup_002.links.new(separate_color_009.outputs[2], math_026.inputs[0])
        #math_026.Value -> combine_color_005.Blue
        nodegroup_002.links.new(math_026.outputs[0], combine_color_005.inputs[2])
        #separate_color_009.Green -> math_025.Value
        nodegroup_002.links.new(separate_color_009.outputs[1], math_025.inputs[0])
        #math_024.Value -> combine_color_005.Red
        nodegroup_002.links.new(math_024.outputs[0], combine_color_005.inputs[0])
        #separate_color_009.Red -> math_024.Value
        nodegroup_002.links.new(separate_color_009.outputs[0], math_024.inputs[0])
        #math_025.Value -> combine_color_005.Green
        nodegroup_002.links.new(math_025.outputs[0], combine_color_005.inputs[1])
        #group_input_1.Mask -> separate_color_009.Color
        nodegroup_002.links.new(group_input_1.outputs[1], separate_color_009.inputs[0])
        #combine_color_005.Color -> group_output_1.Color
        nodegroup_002.links.new(combine_color_005.outputs[0], group_output_1.inputs[0])
        #reroute_001_1.Output -> reroute_1.Input
        nodegroup_002.links.new(reroute_001_1.outputs[0], reroute_1.inputs[0])
        #reroute_1.Output -> math_024.Value
        nodegroup_002.links.new(reroute_1.outputs[0], math_024.inputs[1])
        #reroute_1.Output -> math_025.Value
        nodegroup_002.links.new(reroute_1.outputs[0], math_025.inputs[1])
        #reroute_1.Output -> math_026.Value
        nodegroup_002.links.new(reroute_1.outputs[0], math_026.inputs[1])
        #group_input_1.Mul -> reroute_001_1.Input
        nodegroup_002.links.new(group_input_1.outputs[0], reroute_001_1.inputs[0])
        return nodegroup_002

    nodegroup_002 = nodegroup_002_node_group()

    #initialize NodeGroup.009 node group
    def nodegroup_009_node_group():

        existing = bpy.data.node_groups.get("LAS_Terrain_DetailMix")
        if existing is not None:
            return existing
        nodegroup_009 = bpy.data.node_groups.new(type='ShaderNodeTree', name="LAS_Terrain_DetailMix")

        #initialize nodegroup_009 nodes
        #node Separate Color
        separate_color_1 = nodegroup_009.nodes.new("ShaderNodeSeparateColor")
        separate_color_1.name = "Separate Color"
        separate_color_1.mode = 'RGB'

        #node Math.008
        math_008_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_008_1.name = "Math.008"
        math_008_1.operation = 'MULTIPLY'
        math_008_1.use_clamp = False
        #Value_002
        math_008_1.inputs[2].default_value = 0.5

        #node Reroute.024
        reroute_024 = nodegroup_009.nodes.new("NodeReroute")
        reroute_024.name = "Reroute.024"
        #node Reroute.025
        reroute_025 = nodegroup_009.nodes.new("NodeReroute")
        reroute_025.name = "Reroute.025"
        #node Combine Color.002
        combine_color_002 = nodegroup_009.nodes.new("ShaderNodeCombineColor")
        combine_color_002.name = "Combine Color.002"
        combine_color_002.mode = 'RGB'

        #node Separate Color.003
        separate_color_003 = nodegroup_009.nodes.new("ShaderNodeSeparateColor")
        separate_color_003.name = "Separate Color.003"
        separate_color_003.mode = 'RGB'

        #node Reroute.026
        reroute_026 = nodegroup_009.nodes.new("NodeReroute")
        reroute_026.name = "Reroute.026"
        #node Reroute.027
        reroute_027 = nodegroup_009.nodes.new("NodeReroute")
        reroute_027.name = "Reroute.027"
        #node Reroute.028
        reroute_028 = nodegroup_009.nodes.new("NodeReroute")
        reroute_028.name = "Reroute.028"
        #node Math.010
        math_010_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_010_1.name = "Math.010"
        math_010_1.operation = 'MULTIPLY'
        math_010_1.use_clamp = False
        #Value_002
        math_010_1.inputs[2].default_value = 0.5

        #node Math.009
        math_009_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_009_1.name = "Math.009"
        math_009_1.operation = 'MULTIPLY'
        math_009_1.use_clamp = False
        #Value_002
        math_009_1.inputs[2].default_value = 0.5

        #node Math.011
        math_011 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_011.name = "Math.011"
        math_011.operation = 'MULTIPLY'
        math_011.use_clamp = False
        #Value_002
        math_011.inputs[2].default_value = 0.5

        #node Reroute.029
        reroute_029 = nodegroup_009.nodes.new("NodeReroute")
        reroute_029.name = "Reroute.029"
        #node Reroute.030
        reroute_030 = nodegroup_009.nodes.new("NodeReroute")
        reroute_030.name = "Reroute.030"
        #node Reroute.031
        reroute_031 = nodegroup_009.nodes.new("NodeReroute")
        reroute_031.name = "Reroute.031"
        #node Separate Color.005
        separate_color_005 = nodegroup_009.nodes.new("ShaderNodeSeparateColor")
        separate_color_005.name = "Separate Color.005"
        separate_color_005.mode = 'RGB'

        #node Separate Color.006
        separate_color_006 = nodegroup_009.nodes.new("ShaderNodeSeparateColor")
        separate_color_006.name = "Separate Color.006"
        separate_color_006.mode = 'RGB'

        #node Separate Color.007
        separate_color_007 = nodegroup_009.nodes.new("ShaderNodeSeparateColor")
        separate_color_007.name = "Separate Color.007"
        separate_color_007.mode = 'RGB'

        #node Math.013
        math_013 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_013.name = "Math.013"
        math_013.operation = 'ADD'
        math_013.use_clamp = False
        #Value_002
        math_013.inputs[2].default_value = 0.5

        #node Math.012
        math_012 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_012.name = "Math.012"
        math_012.operation = 'ADD'
        math_012.use_clamp = False
        #Value_002
        math_012.inputs[2].default_value = 0.5

        #node Math.017
        math_017 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_017.name = "Math.017"
        math_017.operation = 'ADD'
        math_017.use_clamp = False
        #Value_002
        math_017.inputs[2].default_value = 0.5

        #node Separate Color.004
        separate_color_004 = nodegroup_009.nodes.new("ShaderNodeSeparateColor")
        separate_color_004.name = "Separate Color.004"
        separate_color_004.mode = 'RGB'

        #node Reroute.032
        reroute_032 = nodegroup_009.nodes.new("NodeReroute")
        reroute_032.name = "Reroute.032"
        #node Combine Color.003
        combine_color_003 = nodegroup_009.nodes.new("ShaderNodeCombineColor")
        combine_color_003.name = "Combine Color.003"
        combine_color_003.mode = 'RGB'

        #node Reroute.033
        reroute_033 = nodegroup_009.nodes.new("NodeReroute")
        reroute_033.name = "Reroute.033"
        #node Reroute.034
        reroute_034 = nodegroup_009.nodes.new("NodeReroute")
        reroute_034.name = "Reroute.034"
        #node Reroute.035
        reroute_035 = nodegroup_009.nodes.new("NodeReroute")
        reroute_035.name = "Reroute.035"
        #node Reroute.036
        reroute_036 = nodegroup_009.nodes.new("NodeReroute")
        reroute_036.name = "Reroute.036"
        #node Reroute.037
        reroute_037 = nodegroup_009.nodes.new("NodeReroute")
        reroute_037.name = "Reroute.037"
        #node Reroute.038
        reroute_038 = nodegroup_009.nodes.new("NodeReroute")
        reroute_038.name = "Reroute.038"
        #node Reroute.039
        reroute_039 = nodegroup_009.nodes.new("NodeReroute")
        reroute_039.name = "Reroute.039"
        #node Reroute.040
        reroute_040 = nodegroup_009.nodes.new("NodeReroute")
        reroute_040.name = "Reroute.040"
        #node Reroute.041
        reroute_041 = nodegroup_009.nodes.new("NodeReroute")
        reroute_041.name = "Reroute.041"
        #node Reroute.042
        reroute_042 = nodegroup_009.nodes.new("NodeReroute")
        reroute_042.name = "Reroute.042"
        #node Reroute.043
        reroute_043 = nodegroup_009.nodes.new("NodeReroute")
        reroute_043.name = "Reroute.043"
        #node Math.015
        math_015 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_015.name = "Math.015"
        math_015.operation = 'ADD'
        math_015.use_clamp = False
        #Value_002
        math_015.inputs[2].default_value = 0.5

        #node Math.016
        math_016 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_016.name = "Math.016"
        math_016.operation = 'ADD'
        math_016.use_clamp = False
        #Value_002
        math_016.inputs[2].default_value = 0.5

        #node Math.014
        math_014 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_014.name = "Math.014"
        math_014.operation = 'ADD'
        math_014.use_clamp = False
        #Value_002
        math_014.inputs[2].default_value = 0.5

        #node Reroute.044
        reroute_044 = nodegroup_009.nodes.new("NodeReroute")
        reroute_044.name = "Reroute.044"
        #node Reroute.045
        reroute_045 = nodegroup_009.nodes.new("NodeReroute")
        reroute_045.name = "Reroute.045"
        #node Reroute.046
        reroute_046 = nodegroup_009.nodes.new("NodeReroute")
        reroute_046.name = "Reroute.046"
        #node Math.024
        math_024_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_024_1.name = "Math.024"
        math_024_1.operation = 'MULTIPLY'
        math_024_1.use_clamp = False
        #Value_002
        math_024_1.inputs[2].default_value = 0.5

        #node Reroute.047
        reroute_047 = nodegroup_009.nodes.new("NodeReroute")
        reroute_047.name = "Reroute.047"
        #node Math.021
        math_021 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_021.name = "Math.021"
        math_021.operation = 'MULTIPLY'
        math_021.use_clamp = False
        #Value_002
        math_021.inputs[2].default_value = 0.5

        #node Math.022
        math_022 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_022.name = "Math.022"
        math_022.operation = 'MULTIPLY'
        math_022.use_clamp = False
        #Value_002
        math_022.inputs[2].default_value = 0.5

        #node Math.023
        math_023 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_023.name = "Math.023"
        math_023.operation = 'MULTIPLY'
        math_023.use_clamp = False
        #Value_002
        math_023.inputs[2].default_value = 0.5

        #node Math.025
        math_025_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_025_1.name = "Math.025"
        math_025_1.operation = 'ADD'
        math_025_1.use_clamp = False
        #Value_002
        math_025_1.inputs[2].default_value = 0.5

        #node Math.026
        math_026_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_026_1.name = "Math.026"
        math_026_1.operation = 'ADD'
        math_026_1.use_clamp = False
        #Value_002
        math_026_1.inputs[2].default_value = 0.5

        #node Math.001
        math_001_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_001_1.name = "Math.001"
        math_001_1.operation = 'MULTIPLY'
        math_001_1.use_clamp = False
        #Value_002
        math_001_1.inputs[2].default_value = 0.5

        #node Math.002
        math_002_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_002_1.name = "Math.002"
        math_002_1.operation = 'MULTIPLY'
        math_002_1.use_clamp = False
        #Value_002
        math_002_1.inputs[2].default_value = 0.5

        #node Combine Color
        combine_color = nodegroup_009.nodes.new("ShaderNodeCombineColor")
        combine_color.name = "Combine Color"
        combine_color.mode = 'RGB'

        #node Math.005
        math_005_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_005_1.name = "Math.005"
        math_005_1.operation = 'MULTIPLY'
        math_005_1.use_clamp = False
        #Value_002
        math_005_1.inputs[2].default_value = 0.5

        #node Separate Color.001
        separate_color_001_1 = nodegroup_009.nodes.new("ShaderNodeSeparateColor")
        separate_color_001_1.name = "Separate Color.001"
        separate_color_001_1.mode = 'RGB'

        #node Combine Color.001
        combine_color_001 = nodegroup_009.nodes.new("ShaderNodeCombineColor")
        combine_color_001.name = "Combine Color.001"
        combine_color_001.mode = 'RGB'

        #node Reroute.048
        reroute_048 = nodegroup_009.nodes.new("NodeReroute")
        reroute_048.name = "Reroute.048"
        #node Math.007
        math_007_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_007_1.name = "Math.007"
        math_007_1.operation = 'MULTIPLY'
        math_007_1.use_clamp = False
        #Value_002
        math_007_1.inputs[2].default_value = 0.5

        #node Math.006
        math_006_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_006_1.name = "Math.006"
        math_006_1.operation = 'MULTIPLY'
        math_006_1.use_clamp = False
        #Value_002
        math_006_1.inputs[2].default_value = 0.5

        #node Math
        math_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_1.name = "Math"
        math_1.operation = 'MULTIPLY'
        math_1.use_clamp = False
        #Value_002
        math_1.inputs[2].default_value = 0.5

        #node Separate Color.002
        separate_color_002 = nodegroup_009.nodes.new("ShaderNodeSeparateColor")
        separate_color_002.name = "Separate Color.002"
        separate_color_002.mode = 'RGB'

        #node Reroute.053
        reroute_053 = nodegroup_009.nodes.new("NodeReroute")
        reroute_053.name = "Reroute.053"
        #node Reroute.054
        reroute_054 = nodegroup_009.nodes.new("NodeReroute")
        reroute_054.name = "Reroute.054"
        #node Reroute.055
        reroute_055 = nodegroup_009.nodes.new("NodeReroute")
        reroute_055.name = "Reroute.055"
        #node Reroute.062
        reroute_062 = nodegroup_009.nodes.new("NodeReroute")
        reroute_062.name = "Reroute.062"
        #node Math.004
        math_004_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_004_1.name = "Math.004"
        math_004_1.operation = 'MULTIPLY'
        math_004_1.use_clamp = False
        #Value_002
        math_004_1.inputs[2].default_value = 0.5

        #node Math.003
        math_003_1 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_003_1.name = "Math.003"
        math_003_1.operation = 'MULTIPLY'
        math_003_1.use_clamp = False
        #Value_002
        math_003_1.inputs[2].default_value = 0.5

        #node Reroute.056
        reroute_056 = nodegroup_009.nodes.new("NodeReroute")
        reroute_056.name = "Reroute.056"
        #node Reroute.064
        reroute_064 = nodegroup_009.nodes.new("NodeReroute")
        reroute_064.name = "Reroute.064"
        #node Reroute.061
        reroute_061 = nodegroup_009.nodes.new("NodeReroute")
        reroute_061.name = "Reroute.061"
        #node Reroute.063
        reroute_063 = nodegroup_009.nodes.new("NodeReroute")
        reroute_063.name = "Reroute.063"
        #node Reroute.066
        reroute_066 = nodegroup_009.nodes.new("NodeReroute")
        reroute_066.name = "Reroute.066"
        #node Reroute.068
        reroute_068 = nodegroup_009.nodes.new("NodeReroute")
        reroute_068.name = "Reroute.068"
        #node Reroute.072
        reroute_072 = nodegroup_009.nodes.new("NodeReroute")
        reroute_072.name = "Reroute.072"
        #node Reroute.065
        reroute_065 = nodegroup_009.nodes.new("NodeReroute")
        reroute_065.name = "Reroute.065"
        #node Reroute.070
        reroute_070 = nodegroup_009.nodes.new("NodeReroute")
        reroute_070.name = "Reroute.070"
        #node Reroute.071
        reroute_071 = nodegroup_009.nodes.new("NodeReroute")
        reroute_071.name = "Reroute.071"
        #node Reroute.075
        reroute_075 = nodegroup_009.nodes.new("NodeReroute")
        reroute_075.name = "Reroute.075"
        #node Reroute.077
        reroute_077 = nodegroup_009.nodes.new("NodeReroute")
        reroute_077.name = "Reroute.077"
        #node Reroute.087
        reroute_087 = nodegroup_009.nodes.new("NodeReroute")
        reroute_087.name = "Reroute.087"
        #node Math.027
        math_027 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_027.name = "Math.027"
        math_027.operation = 'ADD'
        math_027.use_clamp = False
        #Value_002
        math_027.inputs[2].default_value = 0.5

        #node Reroute.067
        reroute_067 = nodegroup_009.nodes.new("NodeReroute")
        reroute_067.name = "Reroute.067"
        #node Reroute.069
        reroute_069 = nodegroup_009.nodes.new("NodeReroute")
        reroute_069.name = "Reroute.069"
        #node Reroute.073
        reroute_073 = nodegroup_009.nodes.new("NodeReroute")
        reroute_073.name = "Reroute.073"
        #node Reroute.074
        reroute_074 = nodegroup_009.nodes.new("NodeReroute")
        reroute_074.name = "Reroute.074"
        #node Reroute.078
        reroute_078 = nodegroup_009.nodes.new("NodeReroute")
        reroute_078.name = "Reroute.078"
        #node Reroute.088
        reroute_088 = nodegroup_009.nodes.new("NodeReroute")
        reroute_088.name = "Reroute.088"
        #node Reroute.089
        reroute_089 = nodegroup_009.nodes.new("NodeReroute")
        reroute_089.name = "Reroute.089"
        #node Reroute.090
        reroute_090 = nodegroup_009.nodes.new("NodeReroute")
        reroute_090.name = "Reroute.090"
        #node Reroute.091
        reroute_091 = nodegroup_009.nodes.new("NodeReroute")
        reroute_091.name = "Reroute.091"
        #node Combine Color.004
        combine_color_004 = nodegroup_009.nodes.new("ShaderNodeCombineColor")
        combine_color_004.name = "Combine Color.004"
        combine_color_004.mode = 'RGB'

        #node Reroute.092
        reroute_092 = nodegroup_009.nodes.new("NodeReroute")
        reroute_092.name = "Reroute.092"
        #node Reroute.095
        reroute_095 = nodegroup_009.nodes.new("NodeReroute")
        reroute_095.name = "Reroute.095"
        #node Reroute.096
        reroute_096 = nodegroup_009.nodes.new("NodeReroute")
        reroute_096.name = "Reroute.096"
        #node Reroute.097
        reroute_097 = nodegroup_009.nodes.new("NodeReroute")
        reroute_097.name = "Reroute.097"
        #node Reroute.098
        reroute_098 = nodegroup_009.nodes.new("NodeReroute")
        reroute_098.name = "Reroute.098"
        #node Reroute.099
        reroute_099 = nodegroup_009.nodes.new("NodeReroute")
        reroute_099.name = "Reroute.099"
        #node Reroute.100
        reroute_100 = nodegroup_009.nodes.new("NodeReroute")
        reroute_100.name = "Reroute.100"
        #node Reroute.101
        reroute_101 = nodegroup_009.nodes.new("NodeReroute")
        reroute_101.name = "Reroute.101"
        #node Reroute.102
        reroute_102 = nodegroup_009.nodes.new("NodeReroute")
        reroute_102.name = "Reroute.102"
        #node Reroute.103
        reroute_103 = nodegroup_009.nodes.new("NodeReroute")
        reroute_103.name = "Reroute.103"
        #node Reroute.104
        reroute_104 = nodegroup_009.nodes.new("NodeReroute")
        reroute_104.name = "Reroute.104"
        #node Reroute.105
        reroute_105 = nodegroup_009.nodes.new("NodeReroute")
        reroute_105.name = "Reroute.105"
        #node Reroute.106
        reroute_106 = nodegroup_009.nodes.new("NodeReroute")
        reroute_106.name = "Reroute.106"
        #node Reroute.107
        reroute_107 = nodegroup_009.nodes.new("NodeReroute")
        reroute_107.name = "Reroute.107"
        #node Reroute.108
        reroute_108 = nodegroup_009.nodes.new("NodeReroute")
        reroute_108.name = "Reroute.108"
        #node Reroute.109
        reroute_109 = nodegroup_009.nodes.new("NodeReroute")
        reroute_109.name = "Reroute.109"
        #node Reroute.110
        reroute_110 = nodegroup_009.nodes.new("NodeReroute")
        reroute_110.name = "Reroute.110"
        #node Reroute.111
        reroute_111 = nodegroup_009.nodes.new("NodeReroute")
        reroute_111.name = "Reroute.111"
        #node Math.019
        math_019 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_019.name = "Math.019"
        math_019.operation = 'ADD'
        math_019.use_clamp = False
        #Value_002
        math_019.inputs[2].default_value = 0.5

        #node Group Output
        group_output_2 = nodegroup_009.nodes.new("NodeGroupOutput")
        group_output_2.name = "Group Output"
        group_output_2.is_active_output = True
        #nodegroup_009 outputs
        #output Output
        compat.new_group_socket(nodegroup_009, 'OUTPUT', 'NodeSocketFloat', "Output", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Output
        compat.new_group_socket(nodegroup_009, 'OUTPUT', 'NodeSocketColor', "Output", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')



        #node Math.018
        math_018 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_018.name = "Math.018"
        math_018.operation = 'ADD'
        math_018.use_clamp = False
        #Value_002
        math_018.inputs[2].default_value = 0.5

        #node Math.020
        math_020 = nodegroup_009.nodes.new("ShaderNodeMath")
        math_020.name = "Math.020"
        math_020.operation = 'ADD'
        math_020.use_clamp = False
        #Value_002
        math_020.inputs[2].default_value = 0.5

        #node Reroute.093
        reroute_093 = nodegroup_009.nodes.new("NodeReroute")
        reroute_093.name = "Reroute.093"
        #node Reroute.094
        reroute_094 = nodegroup_009.nodes.new("NodeReroute")
        reroute_094.name = "Reroute.094"
        #node Reroute.112
        reroute_112 = nodegroup_009.nodes.new("NodeReroute")
        reroute_112.name = "Reroute.112"
        #node Reroute.050
        reroute_050 = nodegroup_009.nodes.new("NodeReroute")
        reroute_050.name = "Reroute.050"
        #node Reroute.051
        reroute_051 = nodegroup_009.nodes.new("NodeReroute")
        reroute_051.name = "Reroute.051"
        #node Reroute.049
        reroute_049 = nodegroup_009.nodes.new("NodeReroute")
        reroute_049.name = "Reroute.049"
        #node Reroute.052
        reroute_052 = nodegroup_009.nodes.new("NodeReroute")
        reroute_052.name = "Reroute.052"
        #node Reroute.060
        reroute_060 = nodegroup_009.nodes.new("NodeReroute")
        reroute_060.name = "Reroute.060"
        #node Reroute.059
        reroute_059 = nodegroup_009.nodes.new("NodeReroute")
        reroute_059.name = "Reroute.059"
        #node Reroute.058
        reroute_058 = nodegroup_009.nodes.new("NodeReroute")
        reroute_058.name = "Reroute.058"
        #node Reroute.057
        reroute_057 = nodegroup_009.nodes.new("NodeReroute")
        reroute_057.name = "Reroute.057"
        #node Group Input
        group_input_2 = nodegroup_009.nodes.new("NodeGroupInput")
        group_input_2.name = "Group Input"
        #nodegroup_009 inputs
        #input RGB Detail R
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketColor', "RGB Detail R", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input RGB Detail G
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketColor', "RGB Detail G", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input RGB Detail B
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketColor', "RGB Detail B", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input RGB Detail A
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketColor', "RGB Detail A", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input A Detail R
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketFloat', "A Detail R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input A Detail G
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketFloat', "A Detail G", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input A Detail B
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketFloat', "A Detail B", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input A Detail A
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketFloat', "A Detail A", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Mask on R
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketFloat', "Mask on R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Mask on G
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketFloat', "Mask on G", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Mask on B
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketFloat', "Mask on B", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Mask on A
        compat.new_group_socket(nodegroup_009, 'INPUT', 'NodeSocketFloat', "Mask on A", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')




        #Set locations
        separate_color_1.location = (-1340.0, 40.0)
        math_008_1.location = (140.0, -660.0)
        reroute_024.location = (280.0, -320.0)
        reroute_025.location = (480.0, -400.0)
        combine_color_002.location = (340.0, -420.0)
        separate_color_003.location = (340.0, -880.0)
        reroute_026.location = (340.0, -400.0)
        reroute_027.location = (340.0, -380.0)
        reroute_028.location = (480.0, -380.0)
        math_010_1.location = (680.0, -640.0)
        math_009_1.location = (680.0, -800.0)
        math_011.location = (680.0, -960.0)
        reroute_029.location = (1020.0, -700.0)
        reroute_030.location = (1080.0, -700.0)
        reroute_031.location = (1080.0, -740.0)
        separate_color_005.location = (1400.0, -520.0)
        separate_color_006.location = (1400.0, -680.0)
        separate_color_007.location = (1400.0, -840.0)
        math_013.location = (1740.0, -300.0)
        math_012.location = (1740.0, -140.0)
        math_017.location = (2060.0, -160.0)
        separate_color_004.location = (1400.0, -360.0)
        reroute_032.location = (820.0, -620.0)
        combine_color_003.location = (880.0, -720.0)
        reroute_033.location = (880.0, -700.0)
        reroute_034.location = (680.0, -620.0)
        reroute_035.location = (680.0, -600.0)
        reroute_036.location = (680.0, -580.0)
        reroute_037.location = (820.0, -600.0)
        reroute_038.location = (820.0, -580.0)
        reroute_039.location = (880.0, -680.0)
        reroute_040.location = (1020.0, -680.0)
        reroute_041.location = (1080.0, -680.0)
        reroute_042.location = (1020.0, -660.0)
        reroute_043.location = (880.0, -660.0)
        math_015.location = (2060.0, -320.0)
        math_016.location = (2060.0, -480.0)
        math_014.location = (1760.0, -460.0)
        reroute_044.location = (-1920.0, -800.0)
        reroute_045.location = (-1920.0, -820.0)
        reroute_046.location = (-1920.0, -840.0)
        math_024_1.location = (-1360.0, 540.0)
        reroute_047.location = (-1920.0, -860.0)
        math_021.location = (-1360.0, 1020.0)
        math_022.location = (-1360.0, 860.0)
        math_023.location = (-1360.0, 700.0)
        math_025_1.location = (-1140.0, 1040.0)
        math_026_1.location = (-960.0, 800.0)
        math_001_1.location = (-960.0, 100.0)
        math_002_1.location = (-960.0, -60.0)
        combine_color.location = (-760.0, 180.0)
        math_005_1.location = (-420.0, -360.0)
        separate_color_001_1.location = (-760.0, -280.0)
        combine_color_001.location = (-220.0, -120.0)
        reroute_048.location = (140.0, -320.0)
        math_007_1.location = (140.0, -340.0)
        math_006_1.location = (140.0, -500.0)
        math_1.location = (-960.0, 260.0)
        separate_color_002.location = (-200.0, -580.0)
        reroute_053.location = (-80.0, -100.0)
        reroute_054.location = (-280.0, -20.0)
        reroute_055.location = (-420.0, -20.0)
        reroute_062.location = (-420.0, 0.0)
        math_004_1.location = (-420.0, -40.0)
        math_003_1.location = (-420.0, -200.0)
        reroute_056.location = (-220.0, -100.0)
        reroute_064.location = (-220.0, -80.0)
        reroute_061.location = (280.0, -300.0)
        reroute_063.location = (140.0, -300.0)
        reroute_066.location = (140.0, -280.0)
        reroute_068.location = (340.0, -360.0)
        reroute_072.location = (880.0, -640.0)
        reroute_065.location = (1080.0, -660.0)
        reroute_070.location = (680.0, -560.0)
        reroute_071.location = (1020.0, -640.0)
        reroute_075.location = (1400.0, -340.0)
        reroute_077.location = (1740.0, -120.0)
        reroute_087.location = (2060.0, -140.0)
        math_027.location = (-780.0, 640.0)
        reroute_067.location = (-280.0, 0.0)
        reroute_069.location = (-80.0, -80.0)
        reroute_073.location = (280.0, -280.0)
        reroute_074.location = (480.0, -360.0)
        reroute_078.location = (820.0, -560.0)
        reroute_088.location = (1080.0, -640.0)
        reroute_089.location = (1540.0, -340.0)
        reroute_090.location = (1880.0, -120.0)
        reroute_091.location = (2200.0, -140.0)
        combine_color_004.location = (2720.0, -160.0)
        reroute_092.location = (2360.0, -60.0)
        reroute_095.location = (2200.0, -680.0)
        reroute_096.location = (2200.0, -700.0)
        reroute_097.location = (2200.0, -660.0)
        reroute_098.location = (2060.0, -660.0)
        reroute_099.location = (2060.0, -680.0)
        reroute_100.location = (2060.0, -700.0)
        reroute_101.location = (1900.0, -640.0)
        reroute_102.location = (1900.0, -660.0)
        reroute_103.location = (1900.0, -680.0)
        reroute_104.location = (480.0, -1040.0)
        reroute_105.location = (340.0, -1040.0)
        reroute_106.location = (-60.0, -740.0)
        reroute_107.location = (-200.0, -740.0)
        reroute_108.location = (-620.0, -440.0)
        reroute_109.location = (-760.0, -440.0)
        reroute_110.location = (-1340.0, -120.0)
        reroute_111.location = (-1200.0, -120.0)
        math_019.location = (2360.0, -400.0)
        group_output_2.location = (3140.0, -160.0)
        math_018.location = (2360.0, -240.0)
        math_020.location = (2360.0, -80.0)
        reroute_093.location = (2500.0, -60.0)
        reroute_094.location = (2720.0, -140.0)
        reroute_112.location = (2860.0, -140.0)
        reroute_050.location = (-1920.0, -720.0)
        reroute_051.location = (-1920.0, -740.0)
        reroute_049.location = (-1920.0, -760.0)
        reroute_052.location = (-1920.0, -780.0)
        reroute_060.location = (-2000.0, -440.0)
        reroute_059.location = (-2000.0, -420.0)
        reroute_058.location = (-2000.0, -400.0)
        reroute_057.location = (-2000.0, -380.0)
        group_input_2.location = (-2580.0, -600.0)

        #Set dimensions
        separate_color_1.width, separate_color_1.height = 140.0, 100.0
        math_008_1.width, math_008_1.height = 140.0, 100.0
        reroute_024.width, reroute_024.height = 16.0, 100.0
        reroute_025.width, reroute_025.height = 16.0, 100.0
        combine_color_002.width, combine_color_002.height = 140.0, 100.0
        separate_color_003.width, separate_color_003.height = 140.0, 100.0
        reroute_026.width, reroute_026.height = 16.0, 100.0
        reroute_027.width, reroute_027.height = 16.0, 100.0
        reroute_028.width, reroute_028.height = 16.0, 100.0
        math_010_1.width, math_010_1.height = 140.0, 100.0
        math_009_1.width, math_009_1.height = 140.0, 100.0
        math_011.width, math_011.height = 140.0, 100.0
        reroute_029.width, reroute_029.height = 16.0, 100.0
        reroute_030.width, reroute_030.height = 16.0, 100.0
        reroute_031.width, reroute_031.height = 16.0, 100.0
        separate_color_005.width, separate_color_005.height = 140.0, 100.0
        separate_color_006.width, separate_color_006.height = 140.0, 100.0
        separate_color_007.width, separate_color_007.height = 140.0, 100.0
        math_013.width, math_013.height = 140.0, 100.0
        math_012.width, math_012.height = 140.0, 100.0
        math_017.width, math_017.height = 140.0, 100.0
        separate_color_004.width, separate_color_004.height = 140.0, 100.0
        reroute_032.width, reroute_032.height = 16.0, 100.0
        combine_color_003.width, combine_color_003.height = 140.0, 100.0
        reroute_033.width, reroute_033.height = 16.0, 100.0
        reroute_034.width, reroute_034.height = 16.0, 100.0
        reroute_035.width, reroute_035.height = 16.0, 100.0
        reroute_036.width, reroute_036.height = 16.0, 100.0
        reroute_037.width, reroute_037.height = 16.0, 100.0
        reroute_038.width, reroute_038.height = 16.0, 100.0
        reroute_039.width, reroute_039.height = 16.0, 100.0
        reroute_040.width, reroute_040.height = 16.0, 100.0
        reroute_041.width, reroute_041.height = 16.0, 100.0
        reroute_042.width, reroute_042.height = 16.0, 100.0
        reroute_043.width, reroute_043.height = 16.0, 100.0
        math_015.width, math_015.height = 140.0, 100.0
        math_016.width, math_016.height = 140.0, 100.0
        math_014.width, math_014.height = 140.0, 100.0
        reroute_044.width, reroute_044.height = 16.0, 100.0
        reroute_045.width, reroute_045.height = 16.0, 100.0
        reroute_046.width, reroute_046.height = 16.0, 100.0
        math_024_1.width, math_024_1.height = 140.0, 100.0
        reroute_047.width, reroute_047.height = 16.0, 100.0
        math_021.width, math_021.height = 140.0, 100.0
        math_022.width, math_022.height = 140.0, 100.0
        math_023.width, math_023.height = 140.0, 100.0
        math_025_1.width, math_025_1.height = 140.0, 100.0
        math_026_1.width, math_026_1.height = 140.0, 100.0
        math_001_1.width, math_001_1.height = 140.0, 100.0
        math_002_1.width, math_002_1.height = 140.0, 100.0
        combine_color.width, combine_color.height = 140.0, 100.0
        math_005_1.width, math_005_1.height = 140.0, 100.0
        separate_color_001_1.width, separate_color_001_1.height = 140.0, 100.0
        combine_color_001.width, combine_color_001.height = 140.0, 100.0
        reroute_048.width, reroute_048.height = 16.0, 100.0
        math_007_1.width, math_007_1.height = 140.0, 100.0
        math_006_1.width, math_006_1.height = 140.0, 100.0
        math_1.width, math_1.height = 140.0, 100.0
        separate_color_002.width, separate_color_002.height = 140.0, 100.0
        reroute_053.width, reroute_053.height = 16.0, 100.0
        reroute_054.width, reroute_054.height = 16.0, 100.0
        reroute_055.width, reroute_055.height = 16.0, 100.0
        reroute_062.width, reroute_062.height = 16.0, 100.0
        math_004_1.width, math_004_1.height = 140.0, 100.0
        math_003_1.width, math_003_1.height = 140.0, 100.0
        reroute_056.width, reroute_056.height = 16.0, 100.0
        reroute_064.width, reroute_064.height = 16.0, 100.0
        reroute_061.width, reroute_061.height = 16.0, 100.0
        reroute_063.width, reroute_063.height = 16.0, 100.0
        reroute_066.width, reroute_066.height = 16.0, 100.0
        reroute_068.width, reroute_068.height = 16.0, 100.0
        reroute_072.width, reroute_072.height = 16.0, 100.0
        reroute_065.width, reroute_065.height = 16.0, 100.0
        reroute_070.width, reroute_070.height = 16.0, 100.0
        reroute_071.width, reroute_071.height = 16.0, 100.0
        reroute_075.width, reroute_075.height = 16.0, 100.0
        reroute_077.width, reroute_077.height = 16.0, 100.0
        reroute_087.width, reroute_087.height = 16.0, 100.0
        math_027.width, math_027.height = 140.0, 100.0
        reroute_067.width, reroute_067.height = 16.0, 100.0
        reroute_069.width, reroute_069.height = 16.0, 100.0
        reroute_073.width, reroute_073.height = 16.0, 100.0
        reroute_074.width, reroute_074.height = 16.0, 100.0
        reroute_078.width, reroute_078.height = 16.0, 100.0
        reroute_088.width, reroute_088.height = 16.0, 100.0
        reroute_089.width, reroute_089.height = 16.0, 100.0
        reroute_090.width, reroute_090.height = 16.0, 100.0
        reroute_091.width, reroute_091.height = 16.0, 100.0
        combine_color_004.width, combine_color_004.height = 140.0, 100.0
        reroute_092.width, reroute_092.height = 16.0, 100.0
        reroute_095.width, reroute_095.height = 16.0, 100.0
        reroute_096.width, reroute_096.height = 16.0, 100.0
        reroute_097.width, reroute_097.height = 16.0, 100.0
        reroute_098.width, reroute_098.height = 16.0, 100.0
        reroute_099.width, reroute_099.height = 16.0, 100.0
        reroute_100.width, reroute_100.height = 16.0, 100.0
        reroute_101.width, reroute_101.height = 16.0, 100.0
        reroute_102.width, reroute_102.height = 16.0, 100.0
        reroute_103.width, reroute_103.height = 16.0, 100.0
        reroute_104.width, reroute_104.height = 16.0, 100.0
        reroute_105.width, reroute_105.height = 16.0, 100.0
        reroute_106.width, reroute_106.height = 16.0, 100.0
        reroute_107.width, reroute_107.height = 16.0, 100.0
        reroute_108.width, reroute_108.height = 16.0, 100.0
        reroute_109.width, reroute_109.height = 16.0, 100.0
        reroute_110.width, reroute_110.height = 16.0, 100.0
        reroute_111.width, reroute_111.height = 16.0, 100.0
        math_019.width, math_019.height = 140.0, 100.0
        group_output_2.width, group_output_2.height = 140.0, 100.0
        math_018.width, math_018.height = 140.0, 100.0
        math_020.width, math_020.height = 140.0, 100.0
        reroute_093.width, reroute_093.height = 16.0, 100.0
        reroute_094.width, reroute_094.height = 16.0, 100.0
        reroute_112.width, reroute_112.height = 16.0, 100.0
        reroute_050.width, reroute_050.height = 16.0, 100.0
        reroute_051.width, reroute_051.height = 16.0, 100.0
        reroute_049.width, reroute_049.height = 16.0, 100.0
        reroute_052.width, reroute_052.height = 16.0, 100.0
        reroute_060.width, reroute_060.height = 16.0, 100.0
        reroute_059.width, reroute_059.height = 16.0, 100.0
        reroute_058.width, reroute_058.height = 16.0, 100.0
        reroute_057.width, reroute_057.height = 16.0, 100.0
        group_input_2.width, group_input_2.height = 140.0, 100.0

        #initialize nodegroup_009 links
        #reroute_053.Output -> reroute_063.Input
        nodegroup_009.links.new(reroute_053.outputs[0], reroute_063.inputs[0])
        #math_012.Value -> math_017.Value
        nodegroup_009.links.new(math_012.outputs[0], math_017.inputs[0])
        #math_014.Value -> math_016.Value
        nodegroup_009.links.new(math_014.outputs[0], math_016.inputs[0])
        #math_007_1.Value -> combine_color_002.Red
        nodegroup_009.links.new(math_007_1.outputs[0], combine_color_002.inputs[0])
        #reroute_077.Output -> reroute_090.Input
        nodegroup_009.links.new(reroute_077.outputs[0], reroute_090.inputs[0])
        #reroute_024.Output -> reroute_026.Input
        nodegroup_009.links.new(reroute_024.outputs[0], reroute_026.inputs[0])
        #reroute_038.Output -> reroute_043.Input
        nodegroup_009.links.new(reroute_038.outputs[0], reroute_043.inputs[0])
        #reroute_091.Output -> reroute_092.Input
        nodegroup_009.links.new(reroute_091.outputs[0], reroute_092.inputs[0])
        #separate_color_007.Green -> reroute_099.Input
        nodegroup_009.links.new(separate_color_007.outputs[1], reroute_099.inputs[0])
        #separate_color_004.Red -> math_012.Value
        nodegroup_009.links.new(separate_color_004.outputs[0], math_012.inputs[0])
        #reroute_039.Output -> reroute_040.Input
        nodegroup_009.links.new(reroute_039.outputs[0], reroute_040.inputs[0])
        #reroute_064.Output -> reroute_069.Input
        nodegroup_009.links.new(reroute_064.outputs[0], reroute_069.inputs[0])
        #reroute_033.Output -> reroute_029.Input
        nodegroup_009.links.new(reroute_033.outputs[0], reroute_029.inputs[0])
        #math_023.Value -> math_026_1.Value
        nodegroup_009.links.new(math_023.outputs[0], math_026_1.inputs[1])
        #math_013.Value -> math_015.Value
        nodegroup_009.links.new(math_013.outputs[0], math_015.inputs[0])
        #reroute_106.Output -> math_006_1.Value
        nodegroup_009.links.new(reroute_106.outputs[0], math_006_1.inputs[1])
        #separate_color_003.Green -> math_009_1.Value
        nodegroup_009.links.new(separate_color_003.outputs[1], math_009_1.inputs[0])
        #math_003_1.Value -> combine_color_001.Green
        nodegroup_009.links.new(math_003_1.outputs[0], combine_color_001.inputs[1])
        #reroute_106.Output -> math_008_1.Value
        nodegroup_009.links.new(reroute_106.outputs[0], math_008_1.inputs[1])
        #math_027.Value -> reroute_062.Input
        nodegroup_009.links.new(math_027.outputs[0], reroute_062.inputs[0])
        #reroute_111.Output -> math_001_1.Value
        nodegroup_009.links.new(reroute_111.outputs[0], math_001_1.inputs[1])
        #reroute_056.Output -> reroute_053.Input
        nodegroup_009.links.new(reroute_056.outputs[0], reroute_053.inputs[0])
        #reroute_032.Output -> reroute_033.Input
        nodegroup_009.links.new(reroute_032.outputs[0], reroute_033.inputs[0])
        #reroute_098.Output -> reroute_097.Input
        nodegroup_009.links.new(reroute_098.outputs[0], reroute_097.inputs[0])
        #reroute_060.Output -> math_024_1.Value
        nodegroup_009.links.new(reroute_060.outputs[0], math_024_1.inputs[0])
        #reroute_110.Output -> reroute_111.Input
        nodegroup_009.links.new(reroute_110.outputs[0], reroute_111.inputs[0])
        #reroute_044.Output -> math_021.Value
        nodegroup_009.links.new(reroute_044.outputs[0], math_021.inputs[1])
        #separate_color_004.Green -> math_013.Value
        nodegroup_009.links.new(separate_color_004.outputs[1], math_013.inputs[0])
        #separate_color_1.Green -> math_001_1.Value
        nodegroup_009.links.new(separate_color_1.outputs[1], math_001_1.inputs[0])
        #combine_color_002.Color -> reroute_034.Input
        nodegroup_009.links.new(combine_color_002.outputs[0], reroute_034.inputs[0])
        #reroute_070.Output -> reroute_078.Input
        nodegroup_009.links.new(reroute_070.outputs[0], reroute_078.inputs[0])
        #separate_color_007.Blue -> reroute_100.Input
        nodegroup_009.links.new(separate_color_007.outputs[2], reroute_100.inputs[0])
        #separate_color_002.Red -> math_007_1.Value
        nodegroup_009.links.new(separate_color_002.outputs[0], math_007_1.inputs[0])
        #reroute_103.Output -> math_016.Value
        nodegroup_009.links.new(reroute_103.outputs[0], math_016.inputs[1])
        #separate_color_006.Blue -> reroute_103.Input
        nodegroup_009.links.new(separate_color_006.outputs[2], reroute_103.inputs[0])
        #reroute_046.Output -> math_023.Value
        nodegroup_009.links.new(reroute_046.outputs[0], math_023.inputs[1])
        #math_022.Value -> math_025_1.Value
        nodegroup_009.links.new(math_022.outputs[0], math_025_1.inputs[1])
        #reroute_099.Output -> reroute_095.Input
        nodegroup_009.links.new(reroute_099.outputs[0], reroute_095.inputs[0])
        #separate_color_005.Blue -> math_014.Value
        nodegroup_009.links.new(separate_color_005.outputs[2], math_014.inputs[1])
        #reroute_062.Output -> reroute_067.Input
        nodegroup_009.links.new(reroute_062.outputs[0], reroute_067.inputs[0])
        #math_008_1.Value -> combine_color_002.Blue
        nodegroup_009.links.new(math_008_1.outputs[0], combine_color_002.inputs[2])
        #math_004_1.Value -> combine_color_001.Red
        nodegroup_009.links.new(math_004_1.outputs[0], combine_color_001.inputs[0])
        #separate_color_002.Green -> math_006_1.Value
        nodegroup_009.links.new(separate_color_002.outputs[1], math_006_1.inputs[0])
        #reroute_073.Output -> reroute_068.Input
        nodegroup_009.links.new(reroute_073.outputs[0], reroute_068.inputs[0])
        #separate_color_007.Red -> reroute_098.Input
        nodegroup_009.links.new(separate_color_007.outputs[0], reroute_098.inputs[0])
        #math_017.Value -> math_020.Value
        nodegroup_009.links.new(math_017.outputs[0], math_020.inputs[0])
        #reroute_095.Output -> math_018.Value
        nodegroup_009.links.new(reroute_095.outputs[0], math_018.inputs[1])
        #reroute_111.Output -> math_1.Value
        nodegroup_009.links.new(reroute_111.outputs[0], math_1.inputs[1])
        #reroute_066.Output -> reroute_073.Input
        nodegroup_009.links.new(reroute_066.outputs[0], reroute_073.inputs[0])
        #reroute_027.Output -> reroute_028.Input
        nodegroup_009.links.new(reroute_027.outputs[0], reroute_028.inputs[0])
        #combine_color_001.Color -> reroute_048.Input
        nodegroup_009.links.new(combine_color_001.outputs[0], reroute_048.inputs[0])
        #reroute_096.Output -> math_019.Value
        nodegroup_009.links.new(reroute_096.outputs[0], math_019.inputs[1])
        #reroute_054.Output -> reroute_056.Input
        nodegroup_009.links.new(reroute_054.outputs[0], reroute_056.inputs[0])
        #math_024_1.Value -> math_027.Value
        nodegroup_009.links.new(math_024_1.outputs[0], math_027.inputs[1])
        #reroute_041.Output -> separate_color_005.Color
        nodegroup_009.links.new(reroute_041.outputs[0], separate_color_005.inputs[0])
        #reroute_057.Output -> math_021.Value
        nodegroup_009.links.new(reroute_057.outputs[0], math_021.inputs[0])
        #reroute_044.Output -> reroute_110.Input
        nodegroup_009.links.new(reroute_044.outputs[0], reroute_110.inputs[0])
        #reroute_061.Output -> reroute_027.Input
        nodegroup_009.links.new(reroute_061.outputs[0], reroute_027.inputs[0])
        #reroute_047.Output -> reroute_105.Input
        nodegroup_009.links.new(reroute_047.outputs[0], reroute_105.inputs[0])
        #reroute_025.Output -> reroute_035.Input
        nodegroup_009.links.new(reroute_025.outputs[0], reroute_035.inputs[0])
        #reroute_045.Output -> math_022.Value
        nodegroup_009.links.new(reroute_045.outputs[0], math_022.inputs[1])
        #reroute_036.Output -> reroute_038.Input
        nodegroup_009.links.new(reroute_036.outputs[0], reroute_038.inputs[0])
        #reroute_030.Output -> separate_color_006.Color
        nodegroup_009.links.new(reroute_030.outputs[0], separate_color_006.inputs[0])
        #reroute_047.Output -> math_024_1.Value
        nodegroup_009.links.new(reroute_047.outputs[0], math_024_1.inputs[1])
        #separate_color_001_1.Red -> math_004_1.Value
        nodegroup_009.links.new(separate_color_001_1.outputs[0], math_004_1.inputs[0])
        #math_005_1.Value -> combine_color_001.Blue
        nodegroup_009.links.new(math_005_1.outputs[0], combine_color_001.inputs[2])
        #reroute_092.Output -> reroute_093.Input
        nodegroup_009.links.new(reroute_092.outputs[0], reroute_093.inputs[0])
        #reroute_107.Output -> reroute_106.Input
        nodegroup_009.links.new(reroute_107.outputs[0], reroute_106.inputs[0])
        #reroute_071.Output -> reroute_088.Input
        nodegroup_009.links.new(reroute_071.outputs[0], reroute_088.inputs[0])
        #reroute_108.Output -> math_004_1.Value
        nodegroup_009.links.new(reroute_108.outputs[0], math_004_1.inputs[1])
        #math_001_1.Value -> combine_color.Green
        nodegroup_009.links.new(math_001_1.outputs[0], combine_color.inputs[1])
        #reroute_059.Output -> math_023.Value
        nodegroup_009.links.new(reroute_059.outputs[0], math_023.inputs[0])
        #math_026_1.Value -> math_027.Value
        nodegroup_009.links.new(math_026_1.outputs[0], math_027.inputs[0])
        #reroute_029.Output -> reroute_030.Input
        nodegroup_009.links.new(reroute_029.outputs[0], reroute_030.inputs[0])
        #reroute_105.Output -> reroute_104.Input
        nodegroup_009.links.new(reroute_105.outputs[0], reroute_104.inputs[0])
        #separate_color_1.Blue -> math_002_1.Value
        nodegroup_009.links.new(separate_color_1.outputs[2], math_002_1.inputs[0])
        #math_006_1.Value -> combine_color_002.Green
        nodegroup_009.links.new(math_006_1.outputs[0], combine_color_002.inputs[1])
        #math_011.Value -> combine_color_003.Blue
        nodegroup_009.links.new(math_011.outputs[0], combine_color_003.inputs[2])
        #separate_color_003.Blue -> math_011.Value
        nodegroup_009.links.new(separate_color_003.outputs[2], math_011.inputs[0])
        #reroute_090.Output -> reroute_087.Input
        nodegroup_009.links.new(reroute_090.outputs[0], reroute_087.inputs[0])
        #math_002_1.Value -> combine_color.Blue
        nodegroup_009.links.new(math_002_1.outputs[0], combine_color.inputs[2])
        #reroute_104.Output -> math_009_1.Value
        nodegroup_009.links.new(reroute_104.outputs[0], math_009_1.inputs[1])
        #reroute_042.Output -> reroute_065.Input
        nodegroup_009.links.new(reroute_042.outputs[0], reroute_065.inputs[0])
        #reroute_075.Output -> reroute_089.Input
        nodegroup_009.links.new(reroute_075.outputs[0], reroute_089.inputs[0])
        #reroute_100.Output -> reroute_096.Input
        nodegroup_009.links.new(reroute_100.outputs[0], reroute_096.inputs[0])
        #reroute_048.Output -> reroute_024.Input
        nodegroup_009.links.new(reroute_048.outputs[0], reroute_024.inputs[0])
        #reroute_028.Output -> reroute_036.Input
        nodegroup_009.links.new(reroute_028.outputs[0], reroute_036.inputs[0])
        #reroute_058.Output -> math_022.Value
        nodegroup_009.links.new(reroute_058.outputs[0], math_022.inputs[0])
        #separate_color_004.Blue -> math_014.Value
        nodegroup_009.links.new(separate_color_004.outputs[2], math_014.inputs[0])
        #reroute_037.Output -> reroute_039.Input
        nodegroup_009.links.new(reroute_037.outputs[0], reroute_039.inputs[0])
        #combine_color_003.Color -> reroute_031.Input
        nodegroup_009.links.new(combine_color_003.outputs[0], reroute_031.inputs[0])
        #reroute_109.Output -> reroute_108.Input
        nodegroup_009.links.new(reroute_109.outputs[0], reroute_108.inputs[0])
        #reroute_063.Output -> reroute_061.Input
        nodegroup_009.links.new(reroute_063.outputs[0], reroute_061.inputs[0])
        #separate_color_006.Green -> reroute_102.Input
        nodegroup_009.links.new(separate_color_006.outputs[1], reroute_102.inputs[0])
        #combine_color.Color -> reroute_055.Input
        nodegroup_009.links.new(combine_color.outputs[0], reroute_055.inputs[0])
        #math_025_1.Value -> math_026_1.Value
        nodegroup_009.links.new(math_025_1.outputs[0], math_026_1.inputs[0])
        #math_016.Value -> math_019.Value
        nodegroup_009.links.new(math_016.outputs[0], math_019.inputs[0])
        #math_009_1.Value -> combine_color_003.Green
        nodegroup_009.links.new(math_009_1.outputs[0], combine_color_003.inputs[1])
        #reroute_067.Output -> reroute_064.Input
        nodegroup_009.links.new(reroute_067.outputs[0], reroute_064.inputs[0])
        #reroute_068.Output -> reroute_074.Input
        nodegroup_009.links.new(reroute_068.outputs[0], reroute_074.inputs[0])
        #reroute_074.Output -> reroute_070.Input
        nodegroup_009.links.new(reroute_074.outputs[0], reroute_070.inputs[0])
        #reroute_104.Output -> math_011.Value
        nodegroup_009.links.new(reroute_104.outputs[0], math_011.inputs[1])
        #reroute_040.Output -> reroute_041.Input
        nodegroup_009.links.new(reroute_040.outputs[0], reroute_041.inputs[0])
        #math_021.Value -> math_025_1.Value
        nodegroup_009.links.new(math_021.outputs[0], math_025_1.inputs[0])
        #reroute_108.Output -> math_003_1.Value
        nodegroup_009.links.new(reroute_108.outputs[0], math_003_1.inputs[1])
        #reroute_088.Output -> reroute_075.Input
        nodegroup_009.links.new(reroute_088.outputs[0], reroute_075.inputs[0])
        #separate_color_001_1.Green -> math_003_1.Value
        nodegroup_009.links.new(separate_color_001_1.outputs[1], math_003_1.inputs[0])
        #reroute_108.Output -> math_005_1.Value
        nodegroup_009.links.new(reroute_108.outputs[0], math_005_1.inputs[1])
        #reroute_106.Output -> math_007_1.Value
        nodegroup_009.links.new(reroute_106.outputs[0], math_007_1.inputs[1])
        #reroute_045.Output -> reroute_109.Input
        nodegroup_009.links.new(reroute_045.outputs[0], reroute_109.inputs[0])
        #reroute_104.Output -> math_010_1.Value
        nodegroup_009.links.new(reroute_104.outputs[0], math_010_1.inputs[1])
        #separate_color_003.Red -> math_010_1.Value
        nodegroup_009.links.new(separate_color_003.outputs[0], math_010_1.inputs[0])
        #reroute_072.Output -> reroute_071.Input
        nodegroup_009.links.new(reroute_072.outputs[0], reroute_071.inputs[0])
        #separate_color_005.Green -> math_013.Value
        nodegroup_009.links.new(separate_color_005.outputs[1], math_013.inputs[1])
        #reroute_055.Output -> reroute_054.Input
        nodegroup_009.links.new(reroute_055.outputs[0], reroute_054.inputs[0])
        #math_1.Value -> combine_color.Red
        nodegroup_009.links.new(math_1.outputs[0], combine_color.inputs[0])
        #reroute_035.Output -> reroute_037.Input
        nodegroup_009.links.new(reroute_035.outputs[0], reroute_037.inputs[0])
        #separate_color_005.Red -> math_012.Value
        nodegroup_009.links.new(separate_color_005.outputs[0], math_012.inputs[1])
        #separate_color_001_1.Blue -> math_005_1.Value
        nodegroup_009.links.new(separate_color_001_1.outputs[2], math_005_1.inputs[0])
        #math_015.Value -> math_018.Value
        nodegroup_009.links.new(math_015.outputs[0], math_018.inputs[0])
        #reroute_097.Output -> math_020.Value
        nodegroup_009.links.new(reroute_097.outputs[0], math_020.inputs[1])
        #reroute_111.Output -> math_002_1.Value
        nodegroup_009.links.new(reroute_111.outputs[0], math_002_1.inputs[1])
        #reroute_026.Output -> reroute_025.Input
        nodegroup_009.links.new(reroute_026.outputs[0], reroute_025.inputs[0])
        #reroute_078.Output -> reroute_072.Input
        nodegroup_009.links.new(reroute_078.outputs[0], reroute_072.inputs[0])
        #reroute_102.Output -> math_015.Value
        nodegroup_009.links.new(reroute_102.outputs[0], math_015.inputs[1])
        #math_010_1.Value -> combine_color_003.Red
        nodegroup_009.links.new(math_010_1.outputs[0], combine_color_003.inputs[0])
        #reroute_046.Output -> reroute_107.Input
        nodegroup_009.links.new(reroute_046.outputs[0], reroute_107.inputs[0])
        #separate_color_006.Red -> reroute_101.Input
        nodegroup_009.links.new(separate_color_006.outputs[0], reroute_101.inputs[0])
        #separate_color_002.Blue -> math_008_1.Value
        nodegroup_009.links.new(separate_color_002.outputs[2], math_008_1.inputs[0])
        #reroute_031.Output -> separate_color_007.Color
        nodegroup_009.links.new(reroute_031.outputs[0], separate_color_007.inputs[0])
        #reroute_101.Output -> math_017.Value
        nodegroup_009.links.new(reroute_101.outputs[0], math_017.inputs[1])
        #reroute_043.Output -> reroute_042.Input
        nodegroup_009.links.new(reroute_043.outputs[0], reroute_042.inputs[0])
        #separate_color_1.Red -> math_1.Value
        nodegroup_009.links.new(separate_color_1.outputs[0], math_1.inputs[0])
        #reroute_034.Output -> reroute_032.Input
        nodegroup_009.links.new(reroute_034.outputs[0], reroute_032.inputs[0])
        #reroute_065.Output -> separate_color_004.Color
        nodegroup_009.links.new(reroute_065.outputs[0], separate_color_004.inputs[0])
        #reroute_069.Output -> reroute_066.Input
        nodegroup_009.links.new(reroute_069.outputs[0], reroute_066.inputs[0])
        #reroute_087.Output -> reroute_091.Input
        nodegroup_009.links.new(reroute_087.outputs[0], reroute_091.inputs[0])
        #reroute_089.Output -> reroute_077.Input
        nodegroup_009.links.new(reroute_089.outputs[0], reroute_077.inputs[0])
        #combine_color_004.Color -> group_output_2.Output
        nodegroup_009.links.new(combine_color_004.outputs[0], group_output_2.inputs[1])
        #math_019.Value -> combine_color_004.Blue
        nodegroup_009.links.new(math_019.outputs[0], combine_color_004.inputs[2])
        #math_018.Value -> combine_color_004.Green
        nodegroup_009.links.new(math_018.outputs[0], combine_color_004.inputs[1])
        #math_020.Value -> combine_color_004.Red
        nodegroup_009.links.new(math_020.outputs[0], combine_color_004.inputs[0])
        #reroute_093.Output -> reroute_094.Input
        nodegroup_009.links.new(reroute_093.outputs[0], reroute_094.inputs[0])
        #reroute_094.Output -> reroute_112.Input
        nodegroup_009.links.new(reroute_094.outputs[0], reroute_112.inputs[0])
        #reroute_112.Output -> group_output_2.Output
        nodegroup_009.links.new(reroute_112.outputs[0], group_output_2.inputs[0])
        #group_input_2.Mask on A -> reroute_047.Input
        nodegroup_009.links.new(group_input_2.outputs[11], reroute_047.inputs[0])
        #group_input_2.Mask on B -> reroute_046.Input
        nodegroup_009.links.new(group_input_2.outputs[10], reroute_046.inputs[0])
        #group_input_2.Mask on G -> reroute_045.Input
        nodegroup_009.links.new(group_input_2.outputs[9], reroute_045.inputs[0])
        #group_input_2.Mask on R -> reroute_044.Input
        nodegroup_009.links.new(group_input_2.outputs[8], reroute_044.inputs[0])
        #group_input_2.A Detail R -> reroute_057.Input
        nodegroup_009.links.new(group_input_2.outputs[4], reroute_057.inputs[0])
        #group_input_2.A Detail G -> reroute_058.Input
        nodegroup_009.links.new(group_input_2.outputs[5], reroute_058.inputs[0])
        #group_input_2.A Detail B -> reroute_059.Input
        nodegroup_009.links.new(group_input_2.outputs[6], reroute_059.inputs[0])
        #group_input_2.A Detail A -> reroute_060.Input
        nodegroup_009.links.new(group_input_2.outputs[7], reroute_060.inputs[0])
        #group_input_2.RGB Detail A -> reroute_052.Input
        nodegroup_009.links.new(group_input_2.outputs[3], reroute_052.inputs[0])
        #group_input_2.RGB Detail B -> reroute_049.Input
        nodegroup_009.links.new(group_input_2.outputs[2], reroute_049.inputs[0])
        #group_input_2.RGB Detail G -> reroute_051.Input
        nodegroup_009.links.new(group_input_2.outputs[1], reroute_051.inputs[0])
        #group_input_2.RGB Detail R -> reroute_050.Input
        nodegroup_009.links.new(group_input_2.outputs[0], reroute_050.inputs[0])
        #reroute_050.Output -> separate_color_1.Color
        nodegroup_009.links.new(reroute_050.outputs[0], separate_color_1.inputs[0])
        #reroute_051.Output -> separate_color_001_1.Color
        nodegroup_009.links.new(reroute_051.outputs[0], separate_color_001_1.inputs[0])
        #reroute_049.Output -> separate_color_002.Color
        nodegroup_009.links.new(reroute_049.outputs[0], separate_color_002.inputs[0])
        #reroute_052.Output -> separate_color_003.Color
        nodegroup_009.links.new(reroute_052.outputs[0], separate_color_003.inputs[0])
        return nodegroup_009

    nodegroup_009 = nodegroup_009_node_group()

    #initialize NodeGroup.008 node group
    def nodegroup_008_node_group():

        existing = bpy.data.node_groups.get("LAS_Terrain_BumpMix")
        if existing is not None:
            return existing
        nodegroup_008 = bpy.data.node_groups.new(type='ShaderNodeTree', name="LAS_Terrain_BumpMix")

        #initialize nodegroup_008 nodes
        #node Reroute.056
        reroute_056_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_056_1.name = "Reroute.056"
        #node Reroute.055
        reroute_055_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_055_1.name = "Reroute.055"
        #node Reroute.054
        reroute_054_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_054_1.name = "Reroute.054"
        #node Reroute.053
        reroute_053_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_053_1.name = "Reroute.053"
        #node Group Input
        group_input_3 = nodegroup_008.nodes.new("NodeGroupInput")
        group_input_3.name = "Group Input"
        #nodegroup_008 inputs
        #input RGB Detail R
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketColor', "RGB Detail R", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input RGB Detail G
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketColor', "RGB Detail G", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input RGB Detail B
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketColor', "RGB Detail B", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input RGB Detail A
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketColor', "RGB Detail A", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input A Detail R
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketFloat', "A Detail R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input A Detail G
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketFloat', "A Detail G", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input A Detail B
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketFloat', "A Detail B", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input A Detail A
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketFloat', "A Detail A", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Mask R
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketFloat', "Mask R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Mask G
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketFloat', "Mask G", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Mask B
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketFloat', "Mask B", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Mask A
        compat.new_group_socket(nodegroup_008, 'INPUT', 'NodeSocketFloat', "Mask A", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group Output
        group_output_3 = nodegroup_008.nodes.new("NodeGroupOutput")
        group_output_3.name = "Group Output"
        group_output_3.is_active_output = True
        #nodegroup_008 outputs
        #output RGB bump
        compat.new_group_socket(nodegroup_008, 'OUTPUT', 'NodeSocketColor', "RGB bump", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #output A bump
        compat.new_group_socket(nodegroup_008, 'OUTPUT', 'NodeSocketFloat', "A bump", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Reroute.084
        reroute_084 = nodegroup_008.nodes.new("NodeReroute")
        reroute_084.name = "Reroute.084"
        #node Separate Color
        separate_color_2 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_2.name = "Separate Color"
        separate_color_2.mode = 'RGB'

        #node Math.008
        math_008_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_008_2.name = "Math.008"
        math_008_2.operation = 'MULTIPLY'
        math_008_2.use_clamp = False
        #Value_002
        math_008_2.inputs[2].default_value = 0.5

        #node Reroute.012
        reroute_012 = nodegroup_008.nodes.new("NodeReroute")
        reroute_012.name = "Reroute.012"
        #node Reroute.019
        reroute_019 = nodegroup_008.nodes.new("NodeReroute")
        reroute_019.name = "Reroute.019"
        #node Combine Color.002
        combine_color_002_1 = nodegroup_008.nodes.new("ShaderNodeCombineColor")
        combine_color_002_1.name = "Combine Color.002"
        combine_color_002_1.mode = 'RGB'

        #node Separate Color.003
        separate_color_003_1 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_003_1.name = "Separate Color.003"
        separate_color_003_1.mode = 'RGB'

        #node Reroute.013
        reroute_013 = nodegroup_008.nodes.new("NodeReroute")
        reroute_013.name = "Reroute.013"
        #node Reroute.015
        reroute_015 = nodegroup_008.nodes.new("NodeReroute")
        reroute_015.name = "Reroute.015"
        #node Reroute.020
        reroute_020 = nodegroup_008.nodes.new("NodeReroute")
        reroute_020.name = "Reroute.020"
        #node Math.010
        math_010_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_010_2.name = "Math.010"
        math_010_2.operation = 'MULTIPLY'
        math_010_2.use_clamp = False
        #Value_002
        math_010_2.inputs[2].default_value = 0.5

        #node Math.009
        math_009_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_009_2.name = "Math.009"
        math_009_2.operation = 'MULTIPLY'
        math_009_2.use_clamp = False
        #Value_002
        math_009_2.inputs[2].default_value = 0.5

        #node Math.011
        math_011_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_011_1.name = "Math.011"
        math_011_1.operation = 'MULTIPLY'
        math_011_1.use_clamp = False
        #Value_002
        math_011_1.inputs[2].default_value = 0.5

        #node Reroute.026
        reroute_026_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_026_1.name = "Reroute.026"
        #node Reroute.005
        reroute_005 = nodegroup_008.nodes.new("NodeReroute")
        reroute_005.name = "Reroute.005"
        #node Reroute.004
        reroute_004_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_004_1.name = "Reroute.004"
        #node Separate Color.005
        separate_color_005_1 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_005_1.name = "Separate Color.005"
        separate_color_005_1.mode = 'RGB'

        #node Separate Color.006
        separate_color_006_1 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_006_1.name = "Separate Color.006"
        separate_color_006_1.mode = 'RGB'

        #node Separate Color.007
        separate_color_007_1 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_007_1.name = "Separate Color.007"
        separate_color_007_1.mode = 'RGB'

        #node Math.013
        math_013_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_013_1.name = "Math.013"
        math_013_1.operation = 'ADD'
        math_013_1.use_clamp = False
        #Value_002
        math_013_1.inputs[2].default_value = 0.5

        #node Math.012
        math_012_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_012_1.name = "Math.012"
        math_012_1.operation = 'ADD'
        math_012_1.use_clamp = False
        #Value_002
        math_012_1.inputs[2].default_value = 0.5

        #node Math.017
        math_017_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_017_1.name = "Math.017"
        math_017_1.operation = 'ADD'
        math_017_1.use_clamp = False
        #Value_002
        math_017_1.inputs[2].default_value = 0.5

        #node Separate Color.004
        separate_color_004_1 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_004_1.name = "Separate Color.004"
        separate_color_004_1.mode = 'RGB'

        #node Reroute.022
        reroute_022 = nodegroup_008.nodes.new("NodeReroute")
        reroute_022.name = "Reroute.022"
        #node Combine Color.003
        combine_color_003_1 = nodegroup_008.nodes.new("ShaderNodeCombineColor")
        combine_color_003_1.name = "Combine Color.003"
        combine_color_003_1.mode = 'RGB'

        #node Reroute.025
        reroute_025_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_025_1.name = "Reroute.025"
        #node Reroute.008
        reroute_008 = nodegroup_008.nodes.new("NodeReroute")
        reroute_008.name = "Reroute.008"
        #node Reroute.011
        reroute_011 = nodegroup_008.nodes.new("NodeReroute")
        reroute_011.name = "Reroute.011"
        #node Reroute.014
        reroute_014 = nodegroup_008.nodes.new("NodeReroute")
        reroute_014.name = "Reroute.014"
        #node Reroute.023
        reroute_023 = nodegroup_008.nodes.new("NodeReroute")
        reroute_023.name = "Reroute.023"
        #node Reroute.024
        reroute_024_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_024_1.name = "Reroute.024"
        #node Reroute.027
        reroute_027_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_027_1.name = "Reroute.027"
        #node Reroute.028
        reroute_028_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_028_1.name = "Reroute.028"
        #node Reroute.006
        reroute_006 = nodegroup_008.nodes.new("NodeReroute")
        reroute_006.name = "Reroute.006"
        #node Reroute.031
        reroute_031_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_031_1.name = "Reroute.031"
        #node Reroute.030
        reroute_030_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_030_1.name = "Reroute.030"
        #node Math.015
        math_015_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_015_1.name = "Math.015"
        math_015_1.operation = 'ADD'
        math_015_1.use_clamp = False
        #Value_002
        math_015_1.inputs[2].default_value = 0.5

        #node Math.016
        math_016_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_016_1.name = "Math.016"
        math_016_1.operation = 'ADD'
        math_016_1.use_clamp = False
        #Value_002
        math_016_1.inputs[2].default_value = 0.5

        #node Math.018
        math_018_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_018_1.name = "Math.018"
        math_018_1.operation = 'ADD'
        math_018_1.use_clamp = False
        #Value_002
        math_018_1.inputs[2].default_value = 0.5

        #node Combine Color.008
        combine_color_008 = nodegroup_008.nodes.new("ShaderNodeCombineColor")
        combine_color_008.name = "Combine Color.008"
        combine_color_008.mode = 'RGB'

        #node Combine Color.007
        combine_color_007 = nodegroup_008.nodes.new("ShaderNodeCombineColor")
        combine_color_007.name = "Combine Color.007"
        combine_color_007.mode = 'RGB'

        #node Combine Color.006
        combine_color_006 = nodegroup_008.nodes.new("ShaderNodeCombineColor")
        combine_color_006.name = "Combine Color.006"
        combine_color_006.mode = 'RGB'

        #node Combine Color.005
        combine_color_005_1 = nodegroup_008.nodes.new("ShaderNodeCombineColor")
        combine_color_005_1.name = "Combine Color.005"
        combine_color_005_1.mode = 'RGB'

        #node Separate Color.008
        separate_color_008 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_008.name = "Separate Color.008"
        separate_color_008.mode = 'RGB'

        #node Separate Color.010
        separate_color_010 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_010.name = "Separate Color.010"
        separate_color_010.mode = 'RGB'

        #node Separate Color.011
        separate_color_011 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_011.name = "Separate Color.011"
        separate_color_011.mode = 'RGB'

        #node Math.014
        math_014_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_014_1.name = "Math.014"
        math_014_1.operation = 'ADD'
        math_014_1.use_clamp = False
        #Value_002
        math_014_1.inputs[2].default_value = 0.5

        #node Reroute.052
        reroute_052_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_052_1.name = "Reroute.052"
        #node Reroute.049
        reroute_049_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_049_1.name = "Reroute.049"
        #node Reroute.051
        reroute_051_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_051_1.name = "Reroute.051"
        #node Reroute.050
        reroute_050_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_050_1.name = "Reroute.050"
        #node Separate Color.009
        separate_color_009_1 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_009_1.name = "Separate Color.009"
        separate_color_009_1.mode = 'RGB'

        #node Reroute.060
        reroute_060_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_060_1.name = "Reroute.060"
        #node Reroute.059
        reroute_059_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_059_1.name = "Reroute.059"
        #node Reroute.058
        reroute_058_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_058_1.name = "Reroute.058"
        #node Reroute.057
        reroute_057_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_057_1.name = "Reroute.057"
        #node Reroute.029
        reroute_029_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_029_1.name = "Reroute.029"
        #node Reroute.042
        reroute_042_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_042_1.name = "Reroute.042"
        #node Reroute.043
        reroute_043_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_043_1.name = "Reroute.043"
        #node Math.024
        math_024_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_024_2.name = "Math.024"
        math_024_2.operation = 'MULTIPLY'
        math_024_2.use_clamp = False
        #Value_002
        math_024_2.inputs[2].default_value = 0.5

        #node Reroute.044
        reroute_044_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_044_1.name = "Reroute.044"
        #node Math.021
        math_021_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_021_1.name = "Math.021"
        math_021_1.operation = 'MULTIPLY'
        math_021_1.use_clamp = False
        #Value_002
        math_021_1.inputs[2].default_value = 0.5

        #node Math.022
        math_022_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_022_1.name = "Math.022"
        math_022_1.operation = 'MULTIPLY'
        math_022_1.use_clamp = False
        #Value_002
        math_022_1.inputs[2].default_value = 0.5

        #node Math.023
        math_023_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_023_1.name = "Math.023"
        math_023_1.operation = 'MULTIPLY'
        math_023_1.use_clamp = False
        #Value_002
        math_023_1.inputs[2].default_value = 0.5

        #node Math.025
        math_025_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_025_2.name = "Math.025"
        math_025_2.operation = 'ADD'
        math_025_2.use_clamp = False
        #Value_002
        math_025_2.inputs[2].default_value = 0.5

        #node Math.026
        math_026_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_026_2.name = "Math.026"
        math_026_2.operation = 'ADD'
        math_026_2.use_clamp = False
        #Value_002
        math_026_2.inputs[2].default_value = 0.5

        #node Math.001
        math_001_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_001_2.name = "Math.001"
        math_001_2.operation = 'MULTIPLY'
        math_001_2.use_clamp = False
        #Value_002
        math_001_2.inputs[2].default_value = 0.5

        #node Math.002
        math_002_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_002_2.name = "Math.002"
        math_002_2.operation = 'MULTIPLY'
        math_002_2.use_clamp = False
        #Value_002
        math_002_2.inputs[2].default_value = 0.5

        #node Combine Color
        combine_color_1 = nodegroup_008.nodes.new("ShaderNodeCombineColor")
        combine_color_1.name = "Combine Color"
        combine_color_1.mode = 'RGB'

        #node Math.005
        math_005_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_005_2.name = "Math.005"
        math_005_2.operation = 'MULTIPLY'
        math_005_2.use_clamp = False
        #Value_002
        math_005_2.inputs[2].default_value = 0.5

        #node Separate Color.001
        separate_color_001_2 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_001_2.name = "Separate Color.001"
        separate_color_001_2.mode = 'RGB'

        #node Combine Color.001
        combine_color_001_1 = nodegroup_008.nodes.new("ShaderNodeCombineColor")
        combine_color_001_1.name = "Combine Color.001"
        combine_color_001_1.mode = 'RGB'

        #node Reroute.009
        reroute_009 = nodegroup_008.nodes.new("NodeReroute")
        reroute_009.name = "Reroute.009"
        #node Math.007
        math_007_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_007_2.name = "Math.007"
        math_007_2.operation = 'MULTIPLY'
        math_007_2.use_clamp = False
        #Value_002
        math_007_2.inputs[2].default_value = 0.5

        #node Math.006
        math_006_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_006_2.name = "Math.006"
        math_006_2.operation = 'MULTIPLY'
        math_006_2.use_clamp = False
        #Value_002
        math_006_2.inputs[2].default_value = 0.5

        #node Math
        math_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_2.name = "Math"
        math_2.operation = 'MULTIPLY'
        math_2.use_clamp = False
        #Value_002
        math_2.inputs[2].default_value = 0.5

        #node Separate Color.002
        separate_color_002_1 = nodegroup_008.nodes.new("ShaderNodeSeparateColor")
        separate_color_002_1.name = "Separate Color.002"
        separate_color_002_1.mode = 'RGB'

        #node Reroute.018
        reroute_018 = nodegroup_008.nodes.new("NodeReroute")
        reroute_018.name = "Reroute.018"
        #node Reroute.021
        reroute_021 = nodegroup_008.nodes.new("NodeReroute")
        reroute_021.name = "Reroute.021"
        #node Reroute.010
        reroute_010 = nodegroup_008.nodes.new("NodeReroute")
        reroute_010.name = "Reroute.010"
        #node Reroute.062
        reroute_062_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_062_1.name = "Reroute.062"
        #node Math.004
        math_004_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_004_2.name = "Math.004"
        math_004_2.operation = 'MULTIPLY'
        math_004_2.use_clamp = False
        #Value_002
        math_004_2.inputs[2].default_value = 0.5

        #node Math.003
        math_003_2 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_003_2.name = "Math.003"
        math_003_2.operation = 'MULTIPLY'
        math_003_2.use_clamp = False
        #Value_002
        math_003_2.inputs[2].default_value = 0.5

        #node Reroute.032
        reroute_032_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_032_1.name = "Reroute.032"
        #node Reroute.064
        reroute_064_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_064_1.name = "Reroute.064"
        #node Reroute.016
        reroute_016 = nodegroup_008.nodes.new("NodeReroute")
        reroute_016.name = "Reroute.016"
        #node Reroute.017
        reroute_017 = nodegroup_008.nodes.new("NodeReroute")
        reroute_017.name = "Reroute.017"
        #node Reroute.066
        reroute_066_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_066_1.name = "Reroute.066"
        #node Reroute.068
        reroute_068_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_068_1.name = "Reroute.068"
        #node Reroute.072
        reroute_072_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_072_1.name = "Reroute.072"
        #node Reroute.007
        reroute_007 = nodegroup_008.nodes.new("NodeReroute")
        reroute_007.name = "Reroute.007"
        #node Reroute.070
        reroute_070_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_070_1.name = "Reroute.070"
        #node Reroute.071
        reroute_071_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_071_1.name = "Reroute.071"
        #node Reroute.075
        reroute_075_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_075_1.name = "Reroute.075"
        #node Reroute.077
        reroute_077_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_077_1.name = "Reroute.077"
        #node Reroute.079
        reroute_079 = nodegroup_008.nodes.new("NodeReroute")
        reroute_079.name = "Reroute.079"
        #node Math.027
        math_027_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_027_1.name = "Math.027"
        math_027_1.operation = 'ADD'
        math_027_1.use_clamp = False
        #Value_002
        math_027_1.inputs[2].default_value = 0.5

        #node Reroute.061
        reroute_061_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_061_1.name = "Reroute.061"
        #node Reroute.063
        reroute_063_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_063_1.name = "Reroute.063"
        #node Reroute.065
        reroute_065_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_065_1.name = "Reroute.065"
        #node Reroute.067
        reroute_067_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_067_1.name = "Reroute.067"
        #node Reroute.069
        reroute_069_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_069_1.name = "Reroute.069"
        #node Reroute.073
        reroute_073_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_073_1.name = "Reroute.073"
        #node Reroute.074
        reroute_074_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_074_1.name = "Reroute.074"
        #node Reroute.076
        reroute_076 = nodegroup_008.nodes.new("NodeReroute")
        reroute_076.name = "Reroute.076"
        #node Reroute.078
        reroute_078_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_078_1.name = "Reroute.078"
        #node Combine Color.004
        combine_color_004_1 = nodegroup_008.nodes.new("ShaderNodeCombineColor")
        combine_color_004_1.name = "Combine Color.004"
        combine_color_004_1.mode = 'RGB'

        #node Reroute.081
        reroute_081 = nodegroup_008.nodes.new("NodeReroute")
        reroute_081.name = "Reroute.081"
        #node Reroute.080
        reroute_080 = nodegroup_008.nodes.new("NodeReroute")
        reroute_080.name = "Reroute.080"
        #node Reroute.083
        reroute_083 = nodegroup_008.nodes.new("NodeReroute")
        reroute_083.name = "Reroute.083"
        #node Reroute.034
        reroute_034_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_034_1.name = "Reroute.034"
        #node Reroute.035
        reroute_035_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_035_1.name = "Reroute.035"
        #node Reroute.033
        reroute_033_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_033_1.name = "Reroute.033"
        #node Reroute.039
        reroute_039_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_039_1.name = "Reroute.039"
        #node Reroute.040
        reroute_040_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_040_1.name = "Reroute.040"
        #node Reroute.041
        reroute_041_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_041_1.name = "Reroute.041"
        #node Reroute.036
        reroute_036_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_036_1.name = "Reroute.036"
        #node Reroute.037
        reroute_037_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_037_1.name = "Reroute.037"
        #node Reroute.038
        reroute_038_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_038_1.name = "Reroute.038"
        #node Reroute.003
        reroute_003_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_003_1.name = "Reroute.003"
        #node Reroute.048
        reroute_048_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_048_1.name = "Reroute.048"
        #node Reroute.002
        reroute_002_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_002_1.name = "Reroute.002"
        #node Reroute.047
        reroute_047_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_047_1.name = "Reroute.047"
        #node Reroute.001
        reroute_001_2 = nodegroup_008.nodes.new("NodeReroute")
        reroute_001_2.name = "Reroute.001"
        #node Reroute.046
        reroute_046_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_046_1.name = "Reroute.046"
        #node Reroute
        reroute_2 = nodegroup_008.nodes.new("NodeReroute")
        reroute_2.name = "Reroute"
        #node Reroute.045
        reroute_045_1 = nodegroup_008.nodes.new("NodeReroute")
        reroute_045_1.name = "Reroute.045"
        #node Math.020
        math_020_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_020_1.name = "Math.020"
        math_020_1.operation = 'ADD'
        math_020_1.use_clamp = False
        #Value_002
        math_020_1.inputs[2].default_value = 0.5

        #node Math.019
        math_019_1 = nodegroup_008.nodes.new("ShaderNodeMath")
        math_019_1.name = "Math.019"
        math_019_1.operation = 'ADD'
        math_019_1.use_clamp = False
        #Value_002
        math_019_1.inputs[2].default_value = 0.5


        #Set locations
        reroute_056_1.location = (-4660.0, -460.0)
        reroute_055_1.location = (-4660.0, -480.0)
        reroute_054_1.location = (-4660.0, -500.0)
        reroute_053_1.location = (-4660.0, -520.0)
        group_input_3.location = (-4860.0, -420.0)
        group_output_3.location = (1393.718994140625, 37.868064880371094)
        reroute_084.location = (1100.0, -140.0)
        separate_color_2.location = (-3100.0, 220.0)
        math_008_2.location = (-1620.0, -480.0)
        reroute_012.location = (-1480.0, -140.0)
        reroute_019.location = (-1280.0, -220.0)
        combine_color_002_1.location = (-1420.0, -240.0)
        separate_color_003_1.location = (-1420.0, -700.0)
        reroute_013.location = (-1420.0, -220.0)
        reroute_015.location = (-1420.0, -200.0)
        reroute_020.location = (-1280.0, -200.0)
        math_010_2.location = (-1080.0, -460.0)
        math_009_2.location = (-1080.0, -620.0)
        math_011_1.location = (-1080.0, -780.0)
        reroute_026_1.location = (-740.0, -520.0)
        reroute_005.location = (-680.0, -520.0)
        reroute_004_1.location = (-680.0, -560.0)
        separate_color_005_1.location = (-360.0, -340.0)
        separate_color_006_1.location = (-360.0, -500.0)
        separate_color_007_1.location = (-360.0, -660.0)
        math_013_1.location = (-20.0, -120.0)
        math_012_1.location = (-20.0, 40.0)
        math_017_1.location = (300.0, 20.0)
        separate_color_004_1.location = (-360.0, -180.0)
        reroute_022.location = (-940.0, -440.0)
        combine_color_003_1.location = (-880.0, -540.0)
        reroute_025_1.location = (-880.0, -520.0)
        reroute_008.location = (-1080.0, -440.0)
        reroute_011.location = (-1080.0, -420.0)
        reroute_014.location = (-1080.0, -400.0)
        reroute_023.location = (-940.0, -420.0)
        reroute_024_1.location = (-940.0, -400.0)
        reroute_027_1.location = (-880.0, -500.0)
        reroute_028_1.location = (-740.0, -500.0)
        reroute_006.location = (-680.0, -500.0)
        reroute_031_1.location = (-740.0, -480.0)
        reroute_030_1.location = (-880.0, -480.0)
        math_015_1.location = (300.0, -140.0)
        math_016_1.location = (300.0, -300.0)
        math_018_1.location = (600.0, -60.0)
        combine_color_008.location = (-3800.0, -60.0)
        combine_color_007.location = (-3800.0, 100.0)
        combine_color_006.location = (-3800.0, 260.0)
        combine_color_005_1.location = (-3800.0, 420.0)
        separate_color_008.location = (-4480.0, 500.0)
        separate_color_010.location = (-4480.0, 180.0)
        separate_color_011.location = (-4480.0, 20.0)
        math_014_1.location = (0.0, -280.0)
        reroute_052_1.location = (-4080.0, -600.0)
        reroute_049_1.location = (-4080.0, -580.0)
        reroute_051_1.location = (-4080.0, -560.0)
        reroute_050_1.location = (-4080.0, -540.0)
        separate_color_009_1.location = (-4480.0, 340.0)
        reroute_060_1.location = (-3960.0, 820.0)
        reroute_059_1.location = (-3960.0, 840.0)
        reroute_058_1.location = (-3960.0, 860.0)
        reroute_057_1.location = (-3960.0, 880.0)
        reroute_029_1.location = (-3680.0, -620.0)
        reroute_042_1.location = (-3680.0, -640.0)
        reroute_043_1.location = (-3680.0, -660.0)
        math_024_2.location = (-3120.0, 720.0)
        reroute_044_1.location = (-3680.0, -680.0)
        math_021_1.location = (-3120.0, 1200.0)
        math_022_1.location = (-3120.0, 1040.0)
        math_023_1.location = (-3120.0, 880.0)
        math_025_2.location = (-2900.0, 1220.0)
        math_026_2.location = (-2720.0, 980.0)
        math_001_2.location = (-2720.0, 280.0)
        math_002_2.location = (-2720.0, 120.0)
        combine_color_1.location = (-2520.0, 360.0)
        math_005_2.location = (-2180.0, -180.0)
        separate_color_001_2.location = (-2520.0, -100.0)
        combine_color_001_1.location = (-1980.0, 60.0)
        reroute_009.location = (-1620.0, -140.0)
        math_007_2.location = (-1620.0, -160.0)
        math_006_2.location = (-1620.0, -320.0)
        math_2.location = (-2720.0, 440.0)
        separate_color_002_1.location = (-1960.0, -400.0)
        reroute_018.location = (-1840.0, 80.0)
        reroute_021.location = (-2040.0, 160.0)
        reroute_010.location = (-2180.0, 160.0)
        reroute_062_1.location = (-2180.0, 180.0)
        math_004_2.location = (-2180.0, 140.0)
        math_003_2.location = (-2180.0, -20.0)
        reroute_032_1.location = (-1980.0, 80.0)
        reroute_064_1.location = (-1980.0, 100.0)
        reroute_016.location = (-1480.0, -120.0)
        reroute_017.location = (-1620.0, -120.0)
        reroute_066_1.location = (-1620.0, -100.0)
        reroute_068_1.location = (-1420.0, -180.0)
        reroute_072_1.location = (-880.0, -460.0)
        reroute_007.location = (-680.0, -480.0)
        reroute_070_1.location = (-1080.0, -380.0)
        reroute_071_1.location = (-740.0, -460.0)
        reroute_075_1.location = (-360.0, -160.0)
        reroute_077_1.location = (-20.0, 60.0)
        reroute_079.location = (300.0, 40.0)
        math_027_1.location = (-2540.0, 820.0)
        reroute_061_1.location = (-2040.0, 180.0)
        reroute_063_1.location = (-1840.0, 100.0)
        reroute_065_1.location = (-1480.0, -100.0)
        reroute_067_1.location = (-1280.0, -180.0)
        reroute_069_1.location = (-940.0, -380.0)
        reroute_073_1.location = (-680.0, -460.0)
        reroute_074_1.location = (-220.0, -160.0)
        reroute_076.location = (120.0, 60.0)
        reroute_078_1.location = (440.0, 40.0)
        combine_color_004_1.location = (960.0, 20.0)
        reroute_081.location = (600.0, 120.0)
        reroute_080.location = (740.0, 120.0)
        reroute_083.location = (960.0, -140.0)
        reroute_034_1.location = (440.0, -500.0)
        reroute_035_1.location = (440.0, -520.0)
        reroute_033_1.location = (440.0, -480.0)
        reroute_039_1.location = (300.0, -480.0)
        reroute_040_1.location = (300.0, -500.0)
        reroute_041_1.location = (300.0, -520.0)
        reroute_036_1.location = (140.0, -460.0)
        reroute_037_1.location = (140.0, -480.0)
        reroute_038_1.location = (140.0, -500.0)
        reroute_003_1.location = (-1280.0, -860.0)
        reroute_048_1.location = (-1420.0, -860.0)
        reroute_002_1.location = (-1820.0, -560.0)
        reroute_047_1.location = (-1960.0, -560.0)
        reroute_001_2.location = (-2380.0, -260.0)
        reroute_046_1.location = (-2520.0, -260.0)
        reroute_2.location = (-3100.0, 60.0)
        reroute_045_1.location = (-2960.0, 60.0)
        math_020_1.location = (600.0, 100.0)
        math_019_1.location = (600.0, -220.0)

        #Set dimensions
        reroute_056_1.width, reroute_056_1.height = 16.0, 100.0
        reroute_055_1.width, reroute_055_1.height = 16.0, 100.0
        reroute_054_1.width, reroute_054_1.height = 16.0, 100.0
        reroute_053_1.width, reroute_053_1.height = 16.0, 100.0
        group_input_3.width, group_input_3.height = 140.0, 100.0
        group_output_3.width, group_output_3.height = 140.0, 100.0
        reroute_084.width, reroute_084.height = 16.0, 100.0
        separate_color_2.width, separate_color_2.height = 140.0, 100.0
        math_008_2.width, math_008_2.height = 140.0, 100.0
        reroute_012.width, reroute_012.height = 16.0, 100.0
        reroute_019.width, reroute_019.height = 16.0, 100.0
        combine_color_002_1.width, combine_color_002_1.height = 140.0, 100.0
        separate_color_003_1.width, separate_color_003_1.height = 140.0, 100.0
        reroute_013.width, reroute_013.height = 16.0, 100.0
        reroute_015.width, reroute_015.height = 16.0, 100.0
        reroute_020.width, reroute_020.height = 16.0, 100.0
        math_010_2.width, math_010_2.height = 140.0, 100.0
        math_009_2.width, math_009_2.height = 140.0, 100.0
        math_011_1.width, math_011_1.height = 140.0, 100.0
        reroute_026_1.width, reroute_026_1.height = 16.0, 100.0
        reroute_005.width, reroute_005.height = 16.0, 100.0
        reroute_004_1.width, reroute_004_1.height = 16.0, 100.0
        separate_color_005_1.width, separate_color_005_1.height = 140.0, 100.0
        separate_color_006_1.width, separate_color_006_1.height = 140.0, 100.0
        separate_color_007_1.width, separate_color_007_1.height = 140.0, 100.0
        math_013_1.width, math_013_1.height = 140.0, 100.0
        math_012_1.width, math_012_1.height = 140.0, 100.0
        math_017_1.width, math_017_1.height = 140.0, 100.0
        separate_color_004_1.width, separate_color_004_1.height = 140.0, 100.0
        reroute_022.width, reroute_022.height = 16.0, 100.0
        combine_color_003_1.width, combine_color_003_1.height = 140.0, 100.0
        reroute_025_1.width, reroute_025_1.height = 16.0, 100.0
        reroute_008.width, reroute_008.height = 16.0, 100.0
        reroute_011.width, reroute_011.height = 16.0, 100.0
        reroute_014.width, reroute_014.height = 16.0, 100.0
        reroute_023.width, reroute_023.height = 16.0, 100.0
        reroute_024_1.width, reroute_024_1.height = 16.0, 100.0
        reroute_027_1.width, reroute_027_1.height = 16.0, 100.0
        reroute_028_1.width, reroute_028_1.height = 16.0, 100.0
        reroute_006.width, reroute_006.height = 16.0, 100.0
        reroute_031_1.width, reroute_031_1.height = 16.0, 100.0
        reroute_030_1.width, reroute_030_1.height = 16.0, 100.0
        math_015_1.width, math_015_1.height = 140.0, 100.0
        math_016_1.width, math_016_1.height = 140.0, 100.0
        math_018_1.width, math_018_1.height = 140.0, 100.0
        combine_color_008.width, combine_color_008.height = 140.0, 100.0
        combine_color_007.width, combine_color_007.height = 140.0, 100.0
        combine_color_006.width, combine_color_006.height = 140.0, 100.0
        combine_color_005_1.width, combine_color_005_1.height = 140.0, 100.0
        separate_color_008.width, separate_color_008.height = 140.0, 100.0
        separate_color_010.width, separate_color_010.height = 140.0, 100.0
        separate_color_011.width, separate_color_011.height = 140.0, 100.0
        math_014_1.width, math_014_1.height = 140.0, 100.0
        reroute_052_1.width, reroute_052_1.height = 16.0, 100.0
        reroute_049_1.width, reroute_049_1.height = 16.0, 100.0
        reroute_051_1.width, reroute_051_1.height = 16.0, 100.0
        reroute_050_1.width, reroute_050_1.height = 16.0, 100.0
        separate_color_009_1.width, separate_color_009_1.height = 140.0, 100.0
        reroute_060_1.width, reroute_060_1.height = 16.0, 100.0
        reroute_059_1.width, reroute_059_1.height = 16.0, 100.0
        reroute_058_1.width, reroute_058_1.height = 16.0, 100.0
        reroute_057_1.width, reroute_057_1.height = 16.0, 100.0
        reroute_029_1.width, reroute_029_1.height = 16.0, 100.0
        reroute_042_1.width, reroute_042_1.height = 16.0, 100.0
        reroute_043_1.width, reroute_043_1.height = 16.0, 100.0
        math_024_2.width, math_024_2.height = 140.0, 100.0
        reroute_044_1.width, reroute_044_1.height = 16.0, 100.0
        math_021_1.width, math_021_1.height = 140.0, 100.0
        math_022_1.width, math_022_1.height = 140.0, 100.0
        math_023_1.width, math_023_1.height = 140.0, 100.0
        math_025_2.width, math_025_2.height = 140.0, 100.0
        math_026_2.width, math_026_2.height = 140.0, 100.0
        math_001_2.width, math_001_2.height = 140.0, 100.0
        math_002_2.width, math_002_2.height = 140.0, 100.0
        combine_color_1.width, combine_color_1.height = 140.0, 100.0
        math_005_2.width, math_005_2.height = 140.0, 100.0
        separate_color_001_2.width, separate_color_001_2.height = 140.0, 100.0
        combine_color_001_1.width, combine_color_001_1.height = 140.0, 100.0
        reroute_009.width, reroute_009.height = 16.0, 100.0
        math_007_2.width, math_007_2.height = 140.0, 100.0
        math_006_2.width, math_006_2.height = 140.0, 100.0
        math_2.width, math_2.height = 140.0, 100.0
        separate_color_002_1.width, separate_color_002_1.height = 140.0, 100.0
        reroute_018.width, reroute_018.height = 16.0, 100.0
        reroute_021.width, reroute_021.height = 16.0, 100.0
        reroute_010.width, reroute_010.height = 16.0, 100.0
        reroute_062_1.width, reroute_062_1.height = 16.0, 100.0
        math_004_2.width, math_004_2.height = 140.0, 100.0
        math_003_2.width, math_003_2.height = 140.0, 100.0
        reroute_032_1.width, reroute_032_1.height = 16.0, 100.0
        reroute_064_1.width, reroute_064_1.height = 16.0, 100.0
        reroute_016.width, reroute_016.height = 16.0, 100.0
        reroute_017.width, reroute_017.height = 16.0, 100.0
        reroute_066_1.width, reroute_066_1.height = 16.0, 100.0
        reroute_068_1.width, reroute_068_1.height = 16.0, 100.0
        reroute_072_1.width, reroute_072_1.height = 16.0, 100.0
        reroute_007.width, reroute_007.height = 16.0, 100.0
        reroute_070_1.width, reroute_070_1.height = 16.0, 100.0
        reroute_071_1.width, reroute_071_1.height = 16.0, 100.0
        reroute_075_1.width, reroute_075_1.height = 16.0, 100.0
        reroute_077_1.width, reroute_077_1.height = 16.0, 100.0
        reroute_079.width, reroute_079.height = 16.0, 100.0
        math_027_1.width, math_027_1.height = 140.0, 100.0
        reroute_061_1.width, reroute_061_1.height = 16.0, 100.0
        reroute_063_1.width, reroute_063_1.height = 16.0, 100.0
        reroute_065_1.width, reroute_065_1.height = 16.0, 100.0
        reroute_067_1.width, reroute_067_1.height = 16.0, 100.0
        reroute_069_1.width, reroute_069_1.height = 16.0, 100.0
        reroute_073_1.width, reroute_073_1.height = 16.0, 100.0
        reroute_074_1.width, reroute_074_1.height = 16.0, 100.0
        reroute_076.width, reroute_076.height = 16.0, 100.0
        reroute_078_1.width, reroute_078_1.height = 16.0, 100.0
        combine_color_004_1.width, combine_color_004_1.height = 140.0, 100.0
        reroute_081.width, reroute_081.height = 16.0, 100.0
        reroute_080.width, reroute_080.height = 16.0, 100.0
        reroute_083.width, reroute_083.height = 16.0, 100.0
        reroute_034_1.width, reroute_034_1.height = 16.0, 100.0
        reroute_035_1.width, reroute_035_1.height = 16.0, 100.0
        reroute_033_1.width, reroute_033_1.height = 16.0, 100.0
        reroute_039_1.width, reroute_039_1.height = 16.0, 100.0
        reroute_040_1.width, reroute_040_1.height = 16.0, 100.0
        reroute_041_1.width, reroute_041_1.height = 16.0, 100.0
        reroute_036_1.width, reroute_036_1.height = 16.0, 100.0
        reroute_037_1.width, reroute_037_1.height = 16.0, 100.0
        reroute_038_1.width, reroute_038_1.height = 16.0, 100.0
        reroute_003_1.width, reroute_003_1.height = 16.0, 100.0
        reroute_048_1.width, reroute_048_1.height = 16.0, 100.0
        reroute_002_1.width, reroute_002_1.height = 16.0, 100.0
        reroute_047_1.width, reroute_047_1.height = 16.0, 100.0
        reroute_001_2.width, reroute_001_2.height = 16.0, 100.0
        reroute_046_1.width, reroute_046_1.height = 16.0, 100.0
        reroute_2.width, reroute_2.height = 16.0, 100.0
        reroute_045_1.width, reroute_045_1.height = 16.0, 100.0
        math_020_1.width, math_020_1.height = 140.0, 100.0
        math_019_1.width, math_019_1.height = 140.0, 100.0

        #initialize nodegroup_008 links
        #reroute_045_1.Output -> math_001_2.Value
        nodegroup_008.links.new(reroute_045_1.outputs[0], math_001_2.inputs[1])
        #separate_color_003_1.Red -> math_010_2.Value
        nodegroup_008.links.new(separate_color_003_1.outputs[0], math_010_2.inputs[0])
        #separate_color_003_1.Blue -> math_011_1.Value
        nodegroup_008.links.new(separate_color_003_1.outputs[2], math_011_1.inputs[0])
        #reroute_048_1.Output -> reroute_003_1.Input
        nodegroup_008.links.new(reroute_048_1.outputs[0], reroute_003_1.inputs[0])
        #math_2.Value -> combine_color_1.Red
        nodegroup_008.links.new(math_2.outputs[0], combine_color_1.inputs[0])
        #math_001_2.Value -> combine_color_1.Green
        nodegroup_008.links.new(math_001_2.outputs[0], combine_color_1.inputs[1])
        #reroute_028_1.Output -> reroute_006.Input
        nodegroup_008.links.new(reroute_028_1.outputs[0], reroute_006.inputs[0])
        #reroute_013.Output -> reroute_019.Input
        nodegroup_008.links.new(reroute_013.outputs[0], reroute_019.inputs[0])
        #math_002_2.Value -> combine_color_1.Blue
        nodegroup_008.links.new(math_002_2.outputs[0], combine_color_1.inputs[2])
        #math_003_2.Value -> combine_color_001_1.Green
        nodegroup_008.links.new(math_003_2.outputs[0], combine_color_001_1.inputs[1])
        #math_004_2.Value -> combine_color_001_1.Red
        nodegroup_008.links.new(math_004_2.outputs[0], combine_color_001_1.inputs[0])
        #math_005_2.Value -> combine_color_001_1.Blue
        nodegroup_008.links.new(math_005_2.outputs[0], combine_color_001_1.inputs[2])
        #math_008_2.Value -> combine_color_002_1.Blue
        nodegroup_008.links.new(math_008_2.outputs[0], combine_color_002_1.inputs[2])
        #math_006_2.Value -> combine_color_002_1.Green
        nodegroup_008.links.new(math_006_2.outputs[0], combine_color_002_1.inputs[1])
        #reroute_039_1.Output -> reroute_033_1.Input
        nodegroup_008.links.new(reroute_039_1.outputs[0], reroute_033_1.inputs[0])
        #math_007_2.Value -> combine_color_002_1.Red
        nodegroup_008.links.new(math_007_2.outputs[0], combine_color_002_1.inputs[0])
        #math_009_2.Value -> combine_color_003_1.Green
        nodegroup_008.links.new(math_009_2.outputs[0], combine_color_003_1.inputs[1])
        #reroute_045_1.Output -> math_2.Value
        nodegroup_008.links.new(reroute_045_1.outputs[0], math_2.inputs[1])
        #combine_color_003_1.Color -> reroute_004_1.Input
        nodegroup_008.links.new(combine_color_003_1.outputs[0], reroute_004_1.inputs[0])
        #math_010_2.Value -> combine_color_003_1.Red
        nodegroup_008.links.new(math_010_2.outputs[0], combine_color_003_1.inputs[0])
        #reroute_032_1.Output -> reroute_018.Input
        nodegroup_008.links.new(reroute_032_1.outputs[0], reroute_018.inputs[0])
        #math_011_1.Value -> combine_color_003_1.Blue
        nodegroup_008.links.new(math_011_1.outputs[0], combine_color_003_1.inputs[2])
        #reroute_015.Output -> reroute_020.Input
        nodegroup_008.links.new(reroute_015.outputs[0], reroute_020.inputs[0])
        #reroute_031_1.Output -> reroute_007.Input
        nodegroup_008.links.new(reroute_031_1.outputs[0], reroute_007.inputs[0])
        #separate_color_006_1.Green -> reroute_037_1.Input
        nodegroup_008.links.new(separate_color_006_1.outputs[1], reroute_037_1.inputs[0])
        #reroute_010.Output -> reroute_021.Input
        nodegroup_008.links.new(reroute_010.outputs[0], reroute_021.inputs[0])
        #combine_color_002_1.Color -> reroute_008.Input
        nodegroup_008.links.new(combine_color_002_1.outputs[0], reroute_008.inputs[0])
        #reroute_003_1.Output -> math_011_1.Value
        nodegroup_008.links.new(reroute_003_1.outputs[0], math_011_1.inputs[1])
        #reroute_018.Output -> reroute_017.Input
        nodegroup_008.links.new(reroute_018.outputs[0], reroute_017.inputs[0])
        #reroute_011.Output -> reroute_023.Input
        nodegroup_008.links.new(reroute_011.outputs[0], reroute_023.inputs[0])
        #reroute_019.Output -> reroute_011.Input
        nodegroup_008.links.new(reroute_019.outputs[0], reroute_011.inputs[0])
        #combine_color_001_1.Color -> reroute_009.Input
        nodegroup_008.links.new(combine_color_001_1.outputs[0], reroute_009.inputs[0])
        #reroute_022.Output -> reroute_025_1.Input
        nodegroup_008.links.new(reroute_022.outputs[0], reroute_025_1.inputs[0])
        #reroute_008.Output -> reroute_022.Input
        nodegroup_008.links.new(reroute_008.outputs[0], reroute_022.inputs[0])
        #reroute_023.Output -> reroute_027_1.Input
        nodegroup_008.links.new(reroute_023.outputs[0], reroute_027_1.inputs[0])
        #reroute_001_2.Output -> math_004_2.Value
        nodegroup_008.links.new(reroute_001_2.outputs[0], math_004_2.inputs[1])
        #reroute_024_1.Output -> reroute_030_1.Input
        nodegroup_008.links.new(reroute_024_1.outputs[0], reroute_030_1.inputs[0])
        #reroute_017.Output -> reroute_016.Input
        nodegroup_008.links.new(reroute_017.outputs[0], reroute_016.inputs[0])
        #reroute_026_1.Output -> reroute_005.Input
        nodegroup_008.links.new(reroute_026_1.outputs[0], reroute_005.inputs[0])
        #reroute_021.Output -> reroute_032_1.Input
        nodegroup_008.links.new(reroute_021.outputs[0], reroute_032_1.inputs[0])
        #reroute_007.Output -> separate_color_004_1.Color
        nodegroup_008.links.new(reroute_007.outputs[0], separate_color_004_1.inputs[0])
        #reroute_006.Output -> separate_color_005_1.Color
        nodegroup_008.links.new(reroute_006.outputs[0], separate_color_005_1.inputs[0])
        #reroute_025_1.Output -> reroute_026_1.Input
        nodegroup_008.links.new(reroute_025_1.outputs[0], reroute_026_1.inputs[0])
        #reroute_005.Output -> separate_color_006_1.Color
        nodegroup_008.links.new(reroute_005.outputs[0], separate_color_006_1.inputs[0])
        #combine_color_1.Color -> reroute_010.Input
        nodegroup_008.links.new(combine_color_1.outputs[0], reroute_010.inputs[0])
        #reroute_020.Output -> reroute_014.Input
        nodegroup_008.links.new(reroute_020.outputs[0], reroute_014.inputs[0])
        #separate_color_004_1.Red -> math_012_1.Value
        nodegroup_008.links.new(separate_color_004_1.outputs[0], math_012_1.inputs[0])
        #separate_color_004_1.Green -> math_013_1.Value
        nodegroup_008.links.new(separate_color_004_1.outputs[1], math_013_1.inputs[0])
        #separate_color_004_1.Blue -> math_014_1.Value
        nodegroup_008.links.new(separate_color_004_1.outputs[2], math_014_1.inputs[0])
        #separate_color_005_1.Red -> math_012_1.Value
        nodegroup_008.links.new(separate_color_005_1.outputs[0], math_012_1.inputs[1])
        #reroute_012.Output -> reroute_013.Input
        nodegroup_008.links.new(reroute_012.outputs[0], reroute_013.inputs[0])
        #separate_color_005_1.Blue -> math_014_1.Value
        nodegroup_008.links.new(separate_color_005_1.outputs[2], math_014_1.inputs[1])
        #math_014_1.Value -> math_016_1.Value
        nodegroup_008.links.new(math_014_1.outputs[0], math_016_1.inputs[0])
        #math_012_1.Value -> math_017_1.Value
        nodegroup_008.links.new(math_012_1.outputs[0], math_017_1.inputs[0])
        #math_013_1.Value -> math_015_1.Value
        nodegroup_008.links.new(math_013_1.outputs[0], math_015_1.inputs[0])
        #reroute_016.Output -> reroute_015.Input
        nodegroup_008.links.new(reroute_016.outputs[0], reroute_015.inputs[0])
        #math_015_1.Value -> math_018_1.Value
        nodegroup_008.links.new(math_015_1.outputs[0], math_018_1.inputs[0])
        #math_017_1.Value -> math_020_1.Value
        nodegroup_008.links.new(math_017_1.outputs[0], math_020_1.inputs[0])
        #math_016_1.Value -> math_019_1.Value
        nodegroup_008.links.new(math_016_1.outputs[0], math_019_1.inputs[0])
        #reroute_035_1.Output -> math_019_1.Value
        nodegroup_008.links.new(reroute_035_1.outputs[0], math_019_1.inputs[1])
        #separate_color_006_1.Red -> reroute_036_1.Input
        nodegroup_008.links.new(separate_color_006_1.outputs[0], reroute_036_1.inputs[0])
        #reroute_036_1.Output -> math_017_1.Value
        nodegroup_008.links.new(reroute_036_1.outputs[0], math_017_1.inputs[1])
        #separate_color_006_1.Blue -> reroute_038_1.Input
        nodegroup_008.links.new(separate_color_006_1.outputs[2], reroute_038_1.inputs[0])
        #reroute_038_1.Output -> math_016_1.Value
        nodegroup_008.links.new(reroute_038_1.outputs[0], math_016_1.inputs[1])
        #separate_color_007_1.Red -> reroute_039_1.Input
        nodegroup_008.links.new(separate_color_007_1.outputs[0], reroute_039_1.inputs[0])
        #separate_color_007_1.Green -> reroute_040_1.Input
        nodegroup_008.links.new(separate_color_007_1.outputs[1], reroute_040_1.inputs[0])
        #separate_color_007_1.Blue -> reroute_041_1.Input
        nodegroup_008.links.new(separate_color_007_1.outputs[2], reroute_041_1.inputs[0])
        #reroute_040_1.Output -> reroute_034_1.Input
        nodegroup_008.links.new(reroute_040_1.outputs[0], reroute_034_1.inputs[0])
        #reroute_041_1.Output -> reroute_035_1.Input
        nodegroup_008.links.new(reroute_041_1.outputs[0], reroute_035_1.inputs[0])
        #separate_color_002_1.Red -> math_007_2.Value
        nodegroup_008.links.new(separate_color_002_1.outputs[0], math_007_2.inputs[0])
        #reroute_033_1.Output -> math_020_1.Value
        nodegroup_008.links.new(reroute_033_1.outputs[0], math_020_1.inputs[1])
        #reroute_030_1.Output -> reroute_031_1.Input
        nodegroup_008.links.new(reroute_030_1.outputs[0], reroute_031_1.inputs[0])
        #reroute_009.Output -> reroute_012.Input
        nodegroup_008.links.new(reroute_009.outputs[0], reroute_012.inputs[0])
        #reroute_034_1.Output -> math_018_1.Value
        nodegroup_008.links.new(reroute_034_1.outputs[0], math_018_1.inputs[1])
        #reroute_027_1.Output -> reroute_028_1.Input
        nodegroup_008.links.new(reroute_027_1.outputs[0], reroute_028_1.inputs[0])
        #separate_color_001_2.Red -> math_004_2.Value
        nodegroup_008.links.new(separate_color_001_2.outputs[0], math_004_2.inputs[0])
        #reroute_2.Output -> reroute_045_1.Input
        nodegroup_008.links.new(reroute_2.outputs[0], reroute_045_1.inputs[0])
        #separate_color_2.Red -> math_2.Value
        nodegroup_008.links.new(separate_color_2.outputs[0], math_2.inputs[0])
        #separate_color_2.Green -> math_001_2.Value
        nodegroup_008.links.new(separate_color_2.outputs[1], math_001_2.inputs[0])
        #separate_color_2.Blue -> math_002_2.Value
        nodegroup_008.links.new(separate_color_2.outputs[2], math_002_2.inputs[0])
        #reroute_045_1.Output -> math_002_2.Value
        nodegroup_008.links.new(reroute_045_1.outputs[0], math_002_2.inputs[1])
        #reroute_001_2.Output -> math_005_2.Value
        nodegroup_008.links.new(reroute_001_2.outputs[0], math_005_2.inputs[1])
        #reroute_001_2.Output -> math_003_2.Value
        nodegroup_008.links.new(reroute_001_2.outputs[0], math_003_2.inputs[1])
        #separate_color_001_2.Green -> math_003_2.Value
        nodegroup_008.links.new(separate_color_001_2.outputs[1], math_003_2.inputs[0])
        #separate_color_003_1.Green -> math_009_2.Value
        nodegroup_008.links.new(separate_color_003_1.outputs[1], math_009_2.inputs[0])
        #separate_color_001_2.Blue -> math_005_2.Value
        nodegroup_008.links.new(separate_color_001_2.outputs[2], math_005_2.inputs[0])
        #reroute_046_1.Output -> reroute_001_2.Input
        nodegroup_008.links.new(reroute_046_1.outputs[0], reroute_001_2.inputs[0])
        #reroute_002_1.Output -> math_008_2.Value
        nodegroup_008.links.new(reroute_002_1.outputs[0], math_008_2.inputs[1])
        #reroute_037_1.Output -> math_015_1.Value
        nodegroup_008.links.new(reroute_037_1.outputs[0], math_015_1.inputs[1])
        #reroute_014.Output -> reroute_024_1.Input
        nodegroup_008.links.new(reroute_014.outputs[0], reroute_024_1.inputs[0])
        #reroute_002_1.Output -> math_006_2.Value
        nodegroup_008.links.new(reroute_002_1.outputs[0], math_006_2.inputs[1])
        #reroute_004_1.Output -> separate_color_007_1.Color
        nodegroup_008.links.new(reroute_004_1.outputs[0], separate_color_007_1.inputs[0])
        #separate_color_005_1.Green -> math_013_1.Value
        nodegroup_008.links.new(separate_color_005_1.outputs[1], math_013_1.inputs[1])
        #separate_color_002_1.Green -> math_006_2.Value
        nodegroup_008.links.new(separate_color_002_1.outputs[1], math_006_2.inputs[0])
        #reroute_002_1.Output -> math_007_2.Value
        nodegroup_008.links.new(reroute_002_1.outputs[0], math_007_2.inputs[1])
        #separate_color_002_1.Blue -> math_008_2.Value
        nodegroup_008.links.new(separate_color_002_1.outputs[2], math_008_2.inputs[0])
        #reroute_047_1.Output -> reroute_002_1.Input
        nodegroup_008.links.new(reroute_047_1.outputs[0], reroute_002_1.inputs[0])
        #reroute_003_1.Output -> math_009_2.Value
        nodegroup_008.links.new(reroute_003_1.outputs[0], math_009_2.inputs[1])
        #reroute_003_1.Output -> math_010_2.Value
        nodegroup_008.links.new(reroute_003_1.outputs[0], math_010_2.inputs[1])
        #reroute_043_1.Output -> reroute_047_1.Input
        nodegroup_008.links.new(reroute_043_1.outputs[0], reroute_047_1.inputs[0])
        #separate_color_008.Green -> combine_color_005_1.Blue
        nodegroup_008.links.new(separate_color_008.outputs[1], combine_color_005_1.inputs[2])
        #separate_color_008.Blue -> combine_color_005_1.Green
        nodegroup_008.links.new(separate_color_008.outputs[2], combine_color_005_1.inputs[1])
        #separate_color_009_1.Blue -> combine_color_006.Green
        nodegroup_008.links.new(separate_color_009_1.outputs[2], combine_color_006.inputs[1])
        #separate_color_009_1.Green -> combine_color_006.Blue
        nodegroup_008.links.new(separate_color_009_1.outputs[1], combine_color_006.inputs[2])
        #separate_color_010.Green -> combine_color_007.Blue
        nodegroup_008.links.new(separate_color_010.outputs[1], combine_color_007.inputs[2])
        #separate_color_010.Blue -> combine_color_007.Green
        nodegroup_008.links.new(separate_color_010.outputs[2], combine_color_007.inputs[1])
        #separate_color_011.Green -> combine_color_008.Blue
        nodegroup_008.links.new(separate_color_011.outputs[1], combine_color_008.inputs[2])
        #separate_color_011.Blue -> combine_color_008.Green
        nodegroup_008.links.new(separate_color_011.outputs[2], combine_color_008.inputs[1])
        #combine_color_005_1.Color -> separate_color_2.Color
        nodegroup_008.links.new(combine_color_005_1.outputs[0], separate_color_2.inputs[0])
        #combine_color_006.Color -> separate_color_001_2.Color
        nodegroup_008.links.new(combine_color_006.outputs[0], separate_color_001_2.inputs[0])
        #combine_color_007.Color -> separate_color_002_1.Color
        nodegroup_008.links.new(combine_color_007.outputs[0], separate_color_002_1.inputs[0])
        #combine_color_008.Color -> separate_color_003_1.Color
        nodegroup_008.links.new(combine_color_008.outputs[0], separate_color_003_1.inputs[0])
        #combine_color_004_1.Color -> group_output_3.RGB bump
        nodegroup_008.links.new(combine_color_004_1.outputs[0], group_output_3.inputs[0])
        #group_input_3.Mask R -> reroute_029_1.Input
        nodegroup_008.links.new(group_input_3.outputs[8], reroute_029_1.inputs[0])
        #group_input_3.Mask G -> reroute_042_1.Input
        nodegroup_008.links.new(group_input_3.outputs[9], reroute_042_1.inputs[0])
        #group_input_3.Mask B -> reroute_043_1.Input
        nodegroup_008.links.new(group_input_3.outputs[10], reroute_043_1.inputs[0])
        #group_input_3.Mask A -> reroute_044_1.Input
        nodegroup_008.links.new(group_input_3.outputs[11], reroute_044_1.inputs[0])
        #reroute_029_1.Output -> reroute_2.Input
        nodegroup_008.links.new(reroute_029_1.outputs[0], reroute_2.inputs[0])
        #reroute_042_1.Output -> reroute_046_1.Input
        nodegroup_008.links.new(reroute_042_1.outputs[0], reroute_046_1.inputs[0])
        #reroute_044_1.Output -> reroute_048_1.Input
        nodegroup_008.links.new(reroute_044_1.outputs[0], reroute_048_1.inputs[0])
        #group_input_3.A Detail A -> reroute_052_1.Input
        nodegroup_008.links.new(group_input_3.outputs[7], reroute_052_1.inputs[0])
        #group_input_3.A Detail B -> reroute_049_1.Input
        nodegroup_008.links.new(group_input_3.outputs[6], reroute_049_1.inputs[0])
        #group_input_3.A Detail G -> reroute_051_1.Input
        nodegroup_008.links.new(group_input_3.outputs[5], reroute_051_1.inputs[0])
        #group_input_3.A Detail R -> reroute_050_1.Input
        nodegroup_008.links.new(group_input_3.outputs[4], reroute_050_1.inputs[0])
        #reroute_052_1.Output -> combine_color_008.Red
        nodegroup_008.links.new(reroute_052_1.outputs[0], combine_color_008.inputs[0])
        #reroute_049_1.Output -> combine_color_007.Red
        nodegroup_008.links.new(reroute_049_1.outputs[0], combine_color_007.inputs[0])
        #reroute_051_1.Output -> combine_color_006.Red
        nodegroup_008.links.new(reroute_051_1.outputs[0], combine_color_006.inputs[0])
        #reroute_050_1.Output -> combine_color_005_1.Red
        nodegroup_008.links.new(reroute_050_1.outputs[0], combine_color_005_1.inputs[0])
        #group_input_3.RGB Detail R -> reroute_056_1.Input
        nodegroup_008.links.new(group_input_3.outputs[0], reroute_056_1.inputs[0])
        #group_input_3.RGB Detail G -> reroute_055_1.Input
        nodegroup_008.links.new(group_input_3.outputs[1], reroute_055_1.inputs[0])
        #group_input_3.RGB Detail B -> reroute_054_1.Input
        nodegroup_008.links.new(group_input_3.outputs[2], reroute_054_1.inputs[0])
        #group_input_3.RGB Detail A -> reroute_053_1.Input
        nodegroup_008.links.new(group_input_3.outputs[3], reroute_053_1.inputs[0])
        #reroute_056_1.Output -> separate_color_008.Color
        nodegroup_008.links.new(reroute_056_1.outputs[0], separate_color_008.inputs[0])
        #reroute_055_1.Output -> separate_color_009_1.Color
        nodegroup_008.links.new(reroute_055_1.outputs[0], separate_color_009_1.inputs[0])
        #reroute_054_1.Output -> separate_color_010.Color
        nodegroup_008.links.new(reroute_054_1.outputs[0], separate_color_010.inputs[0])
        #reroute_053_1.Output -> separate_color_011.Color
        nodegroup_008.links.new(reroute_053_1.outputs[0], separate_color_011.inputs[0])
        #separate_color_008.Red -> reroute_057_1.Input
        nodegroup_008.links.new(separate_color_008.outputs[0], reroute_057_1.inputs[0])
        #separate_color_009_1.Red -> reroute_058_1.Input
        nodegroup_008.links.new(separate_color_009_1.outputs[0], reroute_058_1.inputs[0])
        #separate_color_010.Red -> reroute_059_1.Input
        nodegroup_008.links.new(separate_color_010.outputs[0], reroute_059_1.inputs[0])
        #separate_color_011.Red -> reroute_060_1.Input
        nodegroup_008.links.new(separate_color_011.outputs[0], reroute_060_1.inputs[0])
        #reroute_060_1.Output -> math_024_2.Value
        nodegroup_008.links.new(reroute_060_1.outputs[0], math_024_2.inputs[0])
        #reroute_059_1.Output -> math_023_1.Value
        nodegroup_008.links.new(reroute_059_1.outputs[0], math_023_1.inputs[0])
        #reroute_058_1.Output -> math_022_1.Value
        nodegroup_008.links.new(reroute_058_1.outputs[0], math_022_1.inputs[0])
        #reroute_057_1.Output -> math_021_1.Value
        nodegroup_008.links.new(reroute_057_1.outputs[0], math_021_1.inputs[0])
        #reroute_029_1.Output -> math_021_1.Value
        nodegroup_008.links.new(reroute_029_1.outputs[0], math_021_1.inputs[1])
        #reroute_042_1.Output -> math_022_1.Value
        nodegroup_008.links.new(reroute_042_1.outputs[0], math_022_1.inputs[1])
        #reroute_043_1.Output -> math_023_1.Value
        nodegroup_008.links.new(reroute_043_1.outputs[0], math_023_1.inputs[1])
        #reroute_044_1.Output -> math_024_2.Value
        nodegroup_008.links.new(reroute_044_1.outputs[0], math_024_2.inputs[1])
        #math_021_1.Value -> math_025_2.Value
        nodegroup_008.links.new(math_021_1.outputs[0], math_025_2.inputs[0])
        #math_022_1.Value -> math_025_2.Value
        nodegroup_008.links.new(math_022_1.outputs[0], math_025_2.inputs[1])
        #math_023_1.Value -> math_026_2.Value
        nodegroup_008.links.new(math_023_1.outputs[0], math_026_2.inputs[1])
        #math_025_2.Value -> math_026_2.Value
        nodegroup_008.links.new(math_025_2.outputs[0], math_026_2.inputs[0])
        #math_026_2.Value -> math_027_1.Value
        nodegroup_008.links.new(math_026_2.outputs[0], math_027_1.inputs[0])
        #math_024_2.Value -> math_027_1.Value
        nodegroup_008.links.new(math_024_2.outputs[0], math_027_1.inputs[1])
        #reroute_062_1.Output -> reroute_061_1.Input
        nodegroup_008.links.new(reroute_062_1.outputs[0], reroute_061_1.inputs[0])
        #reroute_064_1.Output -> reroute_063_1.Input
        nodegroup_008.links.new(reroute_064_1.outputs[0], reroute_063_1.inputs[0])
        #reroute_066_1.Output -> reroute_065_1.Input
        nodegroup_008.links.new(reroute_066_1.outputs[0], reroute_065_1.inputs[0])
        #reroute_068_1.Output -> reroute_067_1.Input
        nodegroup_008.links.new(reroute_068_1.outputs[0], reroute_067_1.inputs[0])
        #reroute_070_1.Output -> reroute_069_1.Input
        nodegroup_008.links.new(reroute_070_1.outputs[0], reroute_069_1.inputs[0])
        #reroute_072_1.Output -> reroute_071_1.Input
        nodegroup_008.links.new(reroute_072_1.outputs[0], reroute_071_1.inputs[0])
        #reroute_071_1.Output -> reroute_073_1.Input
        nodegroup_008.links.new(reroute_071_1.outputs[0], reroute_073_1.inputs[0])
        #reroute_075_1.Output -> reroute_074_1.Input
        nodegroup_008.links.new(reroute_075_1.outputs[0], reroute_074_1.inputs[0])
        #reroute_077_1.Output -> reroute_076.Input
        nodegroup_008.links.new(reroute_077_1.outputs[0], reroute_076.inputs[0])
        #reroute_079.Output -> reroute_078_1.Input
        nodegroup_008.links.new(reroute_079.outputs[0], reroute_078_1.inputs[0])
        #reroute_081.Output -> reroute_080.Input
        nodegroup_008.links.new(reroute_081.outputs[0], reroute_080.inputs[0])
        #math_027_1.Value -> reroute_062_1.Input
        nodegroup_008.links.new(math_027_1.outputs[0], reroute_062_1.inputs[0])
        #reroute_061_1.Output -> reroute_064_1.Input
        nodegroup_008.links.new(reroute_061_1.outputs[0], reroute_064_1.inputs[0])
        #reroute_063_1.Output -> reroute_066_1.Input
        nodegroup_008.links.new(reroute_063_1.outputs[0], reroute_066_1.inputs[0])
        #reroute_065_1.Output -> reroute_068_1.Input
        nodegroup_008.links.new(reroute_065_1.outputs[0], reroute_068_1.inputs[0])
        #reroute_067_1.Output -> reroute_070_1.Input
        nodegroup_008.links.new(reroute_067_1.outputs[0], reroute_070_1.inputs[0])
        #reroute_069_1.Output -> reroute_072_1.Input
        nodegroup_008.links.new(reroute_069_1.outputs[0], reroute_072_1.inputs[0])
        #reroute_073_1.Output -> reroute_075_1.Input
        nodegroup_008.links.new(reroute_073_1.outputs[0], reroute_075_1.inputs[0])
        #reroute_074_1.Output -> reroute_077_1.Input
        nodegroup_008.links.new(reroute_074_1.outputs[0], reroute_077_1.inputs[0])
        #reroute_076.Output -> reroute_079.Input
        nodegroup_008.links.new(reroute_076.outputs[0], reroute_079.inputs[0])
        #reroute_078_1.Output -> reroute_081.Input
        nodegroup_008.links.new(reroute_078_1.outputs[0], reroute_081.inputs[0])
        #reroute_080.Output -> combine_color_004_1.Red
        nodegroup_008.links.new(reroute_080.outputs[0], combine_color_004_1.inputs[0])
        #reroute_083.Output -> reroute_084.Input
        nodegroup_008.links.new(reroute_083.outputs[0], reroute_084.inputs[0])
        #math_020_1.Value -> reroute_083.Input
        nodegroup_008.links.new(math_020_1.outputs[0], reroute_083.inputs[0])
        #reroute_084.Output -> group_output_3.A bump
        nodegroup_008.links.new(reroute_084.outputs[0], group_output_3.inputs[1])
        #math_019_1.Value -> combine_color_004_1.Green
        nodegroup_008.links.new(math_019_1.outputs[0], combine_color_004_1.inputs[1])
        #math_018_1.Value -> combine_color_004_1.Blue
        nodegroup_008.links.new(math_018_1.outputs[0], combine_color_004_1.inputs[2])
        return nodegroup_008

    nodegroup_008 = nodegroup_008_node_group()

    #initialize NodeGroup.003 node group
    def nodegroup_003_node_group():

        existing = bpy.data.node_groups.get("LAS_Terrain_BumpSharpMix")
        if existing is not None:
            return existing
        nodegroup_003 = bpy.data.node_groups.new(type='ShaderNodeTree', name="LAS_Terrain_BumpSharpMix")

        #initialize nodegroup_003 nodes
        #node Separate Color
        separate_color_3 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_3.name = "Separate Color"
        separate_color_3.mode = 'RGB'

        #node Math.001
        math_001_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_001_3.name = "Math.001"
        math_001_3.operation = 'MULTIPLY'
        math_001_3.use_clamp = False
        #Value_002
        math_001_3.inputs[2].default_value = 0.5

        #node Math.002
        math_002_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_002_3.name = "Math.002"
        math_002_3.operation = 'MULTIPLY'
        math_002_3.use_clamp = False
        #Value_002
        math_002_3.inputs[2].default_value = 0.5

        #node Math
        math_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_3.name = "Math"
        math_3.operation = 'MULTIPLY'
        math_3.use_clamp = False
        #Value_002
        math_3.inputs[2].default_value = 0.5

        #node Combine Color
        combine_color_2 = nodegroup_003.nodes.new("ShaderNodeCombineColor")
        combine_color_2.name = "Combine Color"
        combine_color_2.mode = 'RGB'

        #node Math.004
        math_004_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_004_3.name = "Math.004"
        math_004_3.operation = 'MULTIPLY'
        math_004_3.use_clamp = False
        #Value_002
        math_004_3.inputs[2].default_value = 0.5

        #node Math.003
        math_003_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_003_3.name = "Math.003"
        math_003_3.operation = 'MULTIPLY'
        math_003_3.use_clamp = False
        #Value_002
        math_003_3.inputs[2].default_value = 0.5

        #node Math.005
        math_005_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_005_3.name = "Math.005"
        math_005_3.operation = 'MULTIPLY'
        math_005_3.use_clamp = False
        #Value_002
        math_005_3.inputs[2].default_value = 0.5

        #node Separate Color.001
        separate_color_001_3 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_001_3.name = "Separate Color.001"
        separate_color_001_3.mode = 'RGB'

        #node Reroute.001
        reroute_001_3 = nodegroup_003.nodes.new("NodeReroute")
        reroute_001_3.name = "Reroute.001"
        #node Reroute
        reroute_3 = nodegroup_003.nodes.new("NodeReroute")
        reroute_3.name = "Reroute"
        #node Reroute.045
        reroute_045_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_045_2.name = "Reroute.045"
        #node Reroute.046
        reroute_046_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_046_2.name = "Reroute.046"
        #node Reroute.021
        reroute_021_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_021_1.name = "Reroute.021"
        #node Reroute.120
        reroute_120 = nodegroup_003.nodes.new("NodeReroute")
        reroute_120.name = "Reroute.120"
        #node Reroute.122
        reroute_122 = nodegroup_003.nodes.new("NodeReroute")
        reroute_122.name = "Reroute.122"
        #node Reroute.124
        reroute_124 = nodegroup_003.nodes.new("NodeReroute")
        reroute_124.name = "Reroute.124"
        #node Reroute.010
        reroute_010_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_010_1.name = "Reroute.010"
        #node Reroute.119
        reroute_119 = nodegroup_003.nodes.new("NodeReroute")
        reroute_119.name = "Reroute.119"
        #node Reroute.118
        reroute_118 = nodegroup_003.nodes.new("NodeReroute")
        reroute_118.name = "Reroute.118"
        #node Reroute.125
        reroute_125 = nodegroup_003.nodes.new("NodeReroute")
        reroute_125.name = "Reroute.125"
        #node Reroute.123
        reroute_123 = nodegroup_003.nodes.new("NodeReroute")
        reroute_123.name = "Reroute.123"
        #node Reroute.121
        reroute_121 = nodegroup_003.nodes.new("NodeReroute")
        reroute_121.name = "Reroute.121"
        #node Combine Color.001
        combine_color_001_2 = nodegroup_003.nodes.new("ShaderNodeCombineColor")
        combine_color_001_2.name = "Combine Color.001"
        combine_color_001_2.mode = 'RGB'

        #node Reroute.018
        reroute_018_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_018_1.name = "Reroute.018"
        #node Reroute.002
        reroute_002_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_002_2.name = "Reroute.002"
        #node Reroute.047
        reroute_047_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_047_2.name = "Reroute.047"
        #node Separate Color.002
        separate_color_002_2 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_002_2.name = "Separate Color.002"
        separate_color_002_2.mode = 'RGB'

        #node Reroute.009
        reroute_009_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_009_1.name = "Reroute.009"
        #node Reroute.032
        reroute_032_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_032_2.name = "Reroute.032"
        #node Reroute.117
        reroute_117 = nodegroup_003.nodes.new("NodeReroute")
        reroute_117.name = "Reroute.117"
        #node Reroute.116
        reroute_116 = nodegroup_003.nodes.new("NodeReroute")
        reroute_116.name = "Reroute.116"
        #node Reroute.017
        reroute_017_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_017_1.name = "Reroute.017"
        #node Reroute.115
        reroute_115 = nodegroup_003.nodes.new("NodeReroute")
        reroute_115.name = "Reroute.115"
        #node Math.007
        math_007_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_007_3.name = "Math.007"
        math_007_3.operation = 'MULTIPLY'
        math_007_3.use_clamp = False
        #Value_002
        math_007_3.inputs[2].default_value = 0.5

        #node Math.006
        math_006_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_006_3.name = "Math.006"
        math_006_3.operation = 'MULTIPLY'
        math_006_3.use_clamp = False
        #Value_002
        math_006_3.inputs[2].default_value = 0.5

        #node Math.008
        math_008_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_008_3.name = "Math.008"
        math_008_3.operation = 'MULTIPLY'
        math_008_3.use_clamp = False
        #Value_002
        math_008_3.inputs[2].default_value = 0.5

        #node Reroute.012
        reroute_012_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_012_1.name = "Reroute.012"
        #node Reroute.019
        reroute_019_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_019_1.name = "Reroute.019"
        #node Combine Color.002
        combine_color_002_2 = nodegroup_003.nodes.new("ShaderNodeCombineColor")
        combine_color_002_2.name = "Combine Color.002"
        combine_color_002_2.mode = 'RGB'

        #node Separate Color.003
        separate_color_003_2 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_003_2.name = "Separate Color.003"
        separate_color_003_2.mode = 'RGB'

        #node Reroute.013
        reroute_013_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_013_1.name = "Reroute.013"
        #node Reroute.016
        reroute_016_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_016_1.name = "Reroute.016"
        #node Reroute.114
        reroute_114 = nodegroup_003.nodes.new("NodeReroute")
        reroute_114.name = "Reroute.114"
        #node Reroute.015
        reroute_015_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_015_1.name = "Reroute.015"
        #node Reroute.113
        reroute_113 = nodegroup_003.nodes.new("NodeReroute")
        reroute_113.name = "Reroute.113"
        #node Reroute.020
        reroute_020_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_020_1.name = "Reroute.020"
        #node Reroute.112
        reroute_112_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_112_1.name = "Reroute.112"
        #node Math.010
        math_010_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_010_3.name = "Math.010"
        math_010_3.operation = 'MULTIPLY'
        math_010_3.use_clamp = False
        #Value_002
        math_010_3.inputs[2].default_value = 0.5

        #node Math.009
        math_009_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_009_3.name = "Math.009"
        math_009_3.operation = 'MULTIPLY'
        math_009_3.use_clamp = False
        #Value_002
        math_009_3.inputs[2].default_value = 0.5

        #node Math.011
        math_011_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_011_2.name = "Math.011"
        math_011_2.operation = 'MULTIPLY'
        math_011_2.use_clamp = False
        #Value_002
        math_011_2.inputs[2].default_value = 0.5

        #node Reroute.026
        reroute_026_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_026_2.name = "Reroute.026"
        #node Reroute.005
        reroute_005_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_005_1.name = "Reroute.005"
        #node Reroute.004
        reroute_004_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_004_2.name = "Reroute.004"
        #node Separate Color.005
        separate_color_005_2 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_005_2.name = "Separate Color.005"
        separate_color_005_2.mode = 'RGB'

        #node Separate Color.006
        separate_color_006_2 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_006_2.name = "Separate Color.006"
        separate_color_006_2.mode = 'RGB'

        #node Separate Color.007
        separate_color_007_2 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_007_2.name = "Separate Color.007"
        separate_color_007_2.mode = 'RGB'

        #node Math.013
        math_013_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_013_2.name = "Math.013"
        math_013_2.operation = 'ADD'
        math_013_2.use_clamp = False
        #Value_002
        math_013_2.inputs[2].default_value = 0.5

        #node Math.012
        math_012_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_012_2.name = "Math.012"
        math_012_2.operation = 'ADD'
        math_012_2.use_clamp = False
        #Value_002
        math_012_2.inputs[2].default_value = 0.5

        #node Math.014
        math_014_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_014_2.name = "Math.014"
        math_014_2.operation = 'ADD'
        math_014_2.use_clamp = False
        #Value_002
        math_014_2.inputs[2].default_value = 0.5

        #node Math.017
        math_017_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_017_2.name = "Math.017"
        math_017_2.operation = 'ADD'
        math_017_2.use_clamp = False
        #Value_002
        math_017_2.inputs[2].default_value = 0.5

        #node Math.020
        math_020_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_020_2.name = "Math.020"
        math_020_2.operation = 'ADD'
        math_020_2.use_clamp = False
        #Value_002
        math_020_2.inputs[2].default_value = 0.5

        #node Math.018
        math_018_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_018_2.name = "Math.018"
        math_018_2.operation = 'ADD'
        math_018_2.use_clamp = False
        #Value_002
        math_018_2.inputs[2].default_value = 0.5

        #node Separate Color.004
        separate_color_004_2 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_004_2.name = "Separate Color.004"
        separate_color_004_2.mode = 'RGB'

        #node Reroute.022
        reroute_022_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_022_1.name = "Reroute.022"
        #node Reroute.101
        reroute_101_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_101_1.name = "Reroute.101"
        #node Reroute.099
        reroute_099_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_099_1.name = "Reroute.099"
        #node Reroute.105
        reroute_105_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_105_1.name = "Reroute.105"
        #node Reroute.103
        reroute_103_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_103_1.name = "Reroute.103"
        #node Reroute.100
        reroute_100_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_100_1.name = "Reroute.100"
        #node Reroute.102
        reroute_102_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_102_1.name = "Reroute.102"
        #node Reroute.104
        reroute_104_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_104_1.name = "Reroute.104"
        #node Combine Color.003
        combine_color_003_2 = nodegroup_003.nodes.new("ShaderNodeCombineColor")
        combine_color_003_2.name = "Combine Color.003"
        combine_color_003_2.mode = 'RGB'

        #node Reroute.025
        reroute_025_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_025_2.name = "Reroute.025"
        #node Reroute.008
        reroute_008_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_008_1.name = "Reroute.008"
        #node Reroute.106
        reroute_106_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_106_1.name = "Reroute.106"
        #node Reroute.011
        reroute_011_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_011_1.name = "Reroute.011"
        #node Reroute.014
        reroute_014_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_014_1.name = "Reroute.014"
        #node Reroute.111
        reroute_111_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_111_1.name = "Reroute.111"
        #node Reroute.023
        reroute_023_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_023_1.name = "Reroute.023"
        #node Reroute.024
        reroute_024_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_024_2.name = "Reroute.024"
        #node Reroute.110
        reroute_110_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_110_1.name = "Reroute.110"
        #node Reroute.027
        reroute_027_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_027_2.name = "Reroute.027"
        #node Reroute.028
        reroute_028_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_028_2.name = "Reroute.028"
        #node Reroute.006
        reroute_006_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_006_1.name = "Reroute.006"
        #node Reroute.007
        reroute_007_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_007_1.name = "Reroute.007"
        #node Reroute.031
        reroute_031_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_031_2.name = "Reroute.031"
        #node Reroute.030
        reroute_030_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_030_2.name = "Reroute.030"
        #node Reroute.107
        reroute_107_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_107_1.name = "Reroute.107"
        #node Reroute.108
        reroute_108_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_108_1.name = "Reroute.108"
        #node Reroute.109
        reroute_109_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_109_1.name = "Reroute.109"
        #node Combine Color.006
        combine_color_006_1 = nodegroup_003.nodes.new("ShaderNodeCombineColor")
        combine_color_006_1.name = "Combine Color.006"
        combine_color_006_1.mode = 'RGB'

        #node Reroute.088
        reroute_088_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_088_1.name = "Reroute.088"
        #node Reroute.093
        reroute_093_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_093_1.name = "Reroute.093"
        #node Reroute.087
        reroute_087_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_087_1.name = "Reroute.087"
        #node Reroute.094
        reroute_094_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_094_1.name = "Reroute.094"
        #node Reroute.098
        reroute_098_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_098_1.name = "Reroute.098"
        #node Reroute.097
        reroute_097_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_097_1.name = "Reroute.097"
        #node Reroute.096
        reroute_096_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_096_1.name = "Reroute.096"
        #node Reroute.095
        reroute_095_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_095_1.name = "Reroute.095"
        #node Math.028
        math_028 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_028.name = "Math.028"
        math_028.operation = 'MULTIPLY'
        math_028.use_clamp = False
        #Value_002
        math_028.inputs[2].default_value = 0.5

        #node Separate Color.010
        separate_color_010_1 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_010_1.name = "Separate Color.010"
        separate_color_010_1.mode = 'RGB'

        #node Reroute.029
        reroute_029_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_029_2.name = "Reroute.029"
        #node Math.015
        math_015_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_015_2.name = "Math.015"
        math_015_2.operation = 'ADD'
        math_015_2.use_clamp = False
        #Value_002
        math_015_2.inputs[2].default_value = 0.5

        #node Math.016
        math_016_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_016_2.name = "Math.016"
        math_016_2.operation = 'ADD'
        math_016_2.use_clamp = False
        #Value_002
        math_016_2.inputs[2].default_value = 0.5

        #node Math.019
        math_019_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_019_2.name = "Math.019"
        math_019_2.operation = 'ADD'
        math_019_2.use_clamp = False
        #Value_002
        math_019_2.inputs[2].default_value = 0.5

        #node Separate Color.008
        separate_color_008_1 = nodegroup_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_008_1.name = "Separate Color.008"
        separate_color_008_1.mode = 'RGB'

        #node Math.029
        math_029 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_029.name = "Math.029"
        math_029.operation = 'MULTIPLY'
        math_029.use_clamp = False
        #Value_002
        math_029.inputs[2].default_value = 0.5

        #node Group Output
        group_output_4 = nodegroup_003.nodes.new("NodeGroupOutput")
        group_output_4.name = "Group Output"
        group_output_4.is_active_output = True
        #nodegroup_003 outputs
        #output Result
        compat.new_group_socket(nodegroup_003, 'OUTPUT', 'NodeSocketColor', "Result", default_value=(0.0, 0.0, 0.0, 0.0), attribute_domain='POINT')



        #node Mix
        mix = nodegroup_003.nodes.new("ShaderNodeMix")
        mix.name = "Mix"
        mix.blend_type = 'MIX'
        mix.clamp_factor = True
        mix.clamp_result = False
        mix.data_type = 'RGBA'
        mix.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix.inputs[2].default_value = 0.0
        #B_Float
        mix.inputs[3].default_value = 0.0
        #A_Vector
        mix.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Reroute.003
        reroute_003_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_003_2.name = "Reroute.003"
        #node Reroute.048
        reroute_048_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_048_2.name = "Reroute.048"
        #node Reroute.053
        reroute_053_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_053_2.name = "Reroute.053"
        #node Reroute.054
        reroute_054_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_054_2.name = "Reroute.054"
        #node Reroute.069
        reroute_069_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_069_2.name = "Reroute.069"
        #node Reroute.070
        reroute_070_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_070_2.name = "Reroute.070"
        #node Reroute.051
        reroute_051_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_051_2.name = "Reroute.051"
        #node Reroute.067
        reroute_067_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_067_2.name = "Reroute.067"
        #node Reroute.052
        reroute_052_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_052_2.name = "Reroute.052"
        #node Reroute.068
        reroute_068_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_068_2.name = "Reroute.068"
        #node Reroute.050
        reroute_050_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_050_2.name = "Reroute.050"
        #node Reroute.066
        reroute_066_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_066_2.name = "Reroute.066"
        #node Reroute.042
        reroute_042_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_042_2.name = "Reroute.042"
        #node Reroute.065
        reroute_065_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_065_2.name = "Reroute.065"
        #node Reroute.039
        reroute_039_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_039_2.name = "Reroute.039"
        #node Reroute.040
        reroute_040_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_040_2.name = "Reroute.040"
        #node Reroute.041
        reroute_041_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_041_2.name = "Reroute.041"
        #node Reroute.049
        reroute_049_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_049_2.name = "Reroute.049"
        #node Reroute.064
        reroute_064_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_064_2.name = "Reroute.064"
        #node Reroute.034
        reroute_034_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_034_2.name = "Reroute.034"
        #node Reroute.035
        reroute_035_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_035_2.name = "Reroute.035"
        #node Reroute.033
        reroute_033_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_033_2.name = "Reroute.033"
        #node Reroute.043
        reroute_043_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_043_2.name = "Reroute.043"
        #node Reroute.063
        reroute_063_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_063_2.name = "Reroute.063"
        #node Reroute.036
        reroute_036_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_036_2.name = "Reroute.036"
        #node Reroute.037
        reroute_037_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_037_2.name = "Reroute.037"
        #node Reroute.038
        reroute_038_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_038_2.name = "Reroute.038"
        #node Reroute.062
        reroute_062_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_062_2.name = "Reroute.062"
        #node Reroute.055
        reroute_055_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_055_2.name = "Reroute.055"
        #node Reroute.059
        reroute_059_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_059_2.name = "Reroute.059"
        #node Reroute.056
        reroute_056_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_056_2.name = "Reroute.056"
        #node Reroute.089
        reroute_089_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_089_1.name = "Reroute.089"
        #node Reroute.092
        reroute_092_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_092_1.name = "Reroute.092"
        #node Math.027
        math_027_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_027_2.name = "Math.027"
        math_027_2.operation = 'MULTIPLY'
        math_027_2.use_clamp = False
        #Value_002
        math_027_2.inputs[2].default_value = 0.5

        #node Reroute.090
        reroute_090_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_090_1.name = "Reroute.090"
        #node Reroute.072
        reroute_072_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_072_2.name = "Reroute.072"
        #node Reroute.074
        reroute_074_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_074_2.name = "Reroute.074"
        #node Reroute.076
        reroute_076_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_076_1.name = "Reroute.076"
        #node Reroute.078
        reroute_078_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_078_2.name = "Reroute.078"
        #node Reroute.080
        reroute_080_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_080_1.name = "Reroute.080"
        #node Reroute.091
        reroute_091_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_091_1.name = "Reroute.091"
        #node Reroute.057
        reroute_057_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_057_2.name = "Reroute.057"
        #node Reroute.058
        reroute_058_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_058_2.name = "Reroute.058"
        #node Math.025
        math_025_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_025_3.name = "Math.025"
        math_025_3.operation = 'DIVIDE'
        math_025_3.use_clamp = False
        #Value
        math_025_3.inputs[0].default_value = 1.0
        #Value_001
        math_025_3.inputs[1].default_value = 2.200000047683716
        #Value_002
        math_025_3.inputs[2].default_value = 0.5

        #node Math.024
        math_024_3 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_024_3.name = "Math.024"
        math_024_3.operation = 'POWER'
        math_024_3.use_clamp = False
        #Value_002
        math_024_3.inputs[2].default_value = 0.5

        #node Reroute.071
        reroute_071_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_071_2.name = "Reroute.071"
        #node Reroute.073
        reroute_073_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_073_2.name = "Reroute.073"
        #node Reroute.075
        reroute_075_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_075_2.name = "Reroute.075"
        #node Reroute.077
        reroute_077_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_077_2.name = "Reroute.077"
        #node Reroute.079
        reroute_079_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_079_1.name = "Reroute.079"
        #node Reroute.061
        reroute_061_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_061_2.name = "Reroute.061"
        #node Reroute.060
        reroute_060_2 = nodegroup_003.nodes.new("NodeReroute")
        reroute_060_2.name = "Reroute.060"
        #node Reroute.082
        reroute_082 = nodegroup_003.nodes.new("NodeReroute")
        reroute_082.name = "Reroute.082"
        #node Reroute.081
        reroute_081_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_081_1.name = "Reroute.081"
        #node Reroute.083
        reroute_083_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_083_1.name = "Reroute.083"
        #node Math.023
        math_023_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_023_2.name = "Math.023"
        math_023_2.operation = 'MULTIPLY'
        math_023_2.use_clamp = False
        #Value_002
        math_023_2.inputs[2].default_value = 0.5

        #node Math.022
        math_022_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_022_2.name = "Math.022"
        math_022_2.operation = 'MULTIPLY'
        math_022_2.use_clamp = False
        #Value_002
        math_022_2.inputs[2].default_value = 0.5

        #node Math.021
        math_021_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_021_2.name = "Math.021"
        math_021_2.operation = 'MULTIPLY'
        math_021_2.use_clamp = False
        #Value_002
        math_021_2.inputs[2].default_value = 0.5

        #node Combine Color.004
        combine_color_004_2 = nodegroup_003.nodes.new("ShaderNodeCombineColor")
        combine_color_004_2.name = "Combine Color.004"
        combine_color_004_2.mode = 'RGB'

        #node Group Input
        group_input_4 = nodegroup_003.nodes.new("NodeGroupInput")
        group_input_4.name = "Group Input"
        #nodegroup_003 inputs
        #input Enable Hemi AO
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketFloat', "Enable Hemi AO", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Color
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketColor', "Color", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Color
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketColor', "Color", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Color
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketColor', "Color", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Color
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketColor', "Color", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT')

        #input Input
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketFloat', "Input", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Input
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketFloat', "Input", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Input
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketFloat', "Input", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Input
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketFloat', "Input", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #input Terrain mask RGB
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketColor', "Terrain mask RGB", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #input Gamma correction
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketFloat', "Gamma correction", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT')

        #input Terrain mask A
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketFloat', "Terrain mask A", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Mix.001
        mix_001 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_001.name = "Mix.001"
        mix_001.blend_type = 'MIX'
        mix_001.clamp_factor = True
        mix_001.clamp_result = False
        mix_001.data_type = 'FLOAT'
        mix_001.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_001.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_001.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_001.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_001.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_001.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Reroute.084
        reroute_084_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_084_1.name = "Reroute.084"

        #Set locations
        separate_color_3.location = (-2800.0, 480.0)
        math_001_3.location = (-2420.0, 540.0)
        math_002_3.location = (-2420.0, 380.0)
        math_3.location = (-2420.0, 700.0)
        combine_color_2.location = (-2220.0, 620.0)
        math_004_3.location = (-1880.0, 400.0)
        math_003_3.location = (-1880.0, 240.0)
        math_005_3.location = (-1880.0, 80.0)
        separate_color_001_3.location = (-2220.0, 160.0)
        reroute_001_3.location = (-2080.0, -20.0)
        reroute_3.location = (-2800.0, 300.0)
        reroute_045_2.location = (-2660.0, 300.0)
        reroute_046_2.location = (-2220.0, -20.0)
        reroute_021_1.location = (-1740.0, 420.0)
        reroute_120.location = (-2080.0, 640.0)
        reroute_122.location = (-2280.0, 720.0)
        reroute_124.location = (-2660.0, 500.0)
        reroute_010_1.location = (-1880.0, 420.0)
        reroute_119.location = (-1880.0, 440.0)
        reroute_118.location = (-1740.0, 440.0)
        reroute_125.location = (-2800.0, 500.0)
        reroute_123.location = (-2420.0, 720.0)
        reroute_121.location = (-2220.0, 640.0)
        combine_color_001_2.location = (-1680.0, 320.0)
        reroute_018_1.location = (-1540.0, 340.0)
        reroute_002_2.location = (-1520.0, -320.0)
        reroute_047_2.location = (-1660.0, -320.0)
        separate_color_002_2.location = (-1660.0, -140.0)
        reroute_009_1.location = (-1320.0, 120.0)
        reroute_032_2.location = (-1680.0, 340.0)
        reroute_117.location = (-1680.0, 360.0)
        reroute_116.location = (-1540.0, 360.0)
        reroute_017_1.location = (-1320.0, 140.0)
        reroute_115.location = (-1320.0, 160.0)
        math_007_3.location = (-1320.0, 100.0)
        math_006_3.location = (-1320.0, -60.0)
        math_008_3.location = (-1320.0, -220.0)
        reroute_012_1.location = (-1180.0, 120.0)
        reroute_019_1.location = (-980.0, 40.0)
        combine_color_002_2.location = (-1120.0, 20.0)
        separate_color_003_2.location = (-1120.0, -440.0)
        reroute_013_1.location = (-1120.0, 40.0)
        reroute_016_1.location = (-1180.0, 140.0)
        reroute_114.location = (-1180.0, 160.0)
        reroute_015_1.location = (-1120.0, 60.0)
        reroute_113.location = (-1120.0, 80.0)
        reroute_020_1.location = (-980.0, 60.0)
        reroute_112_1.location = (-980.0, 80.0)
        math_010_3.location = (-780.0, -200.0)
        math_009_3.location = (-780.0, -360.0)
        math_011_2.location = (-780.0, -520.0)
        reroute_026_2.location = (-440.0, -260.0)
        reroute_005_1.location = (-380.0, -260.0)
        reroute_004_2.location = (-380.0, -300.0)
        separate_color_005_2.location = (-60.0, -80.0)
        separate_color_006_2.location = (-60.0, -240.0)
        separate_color_007_2.location = (-60.0, -400.0)
        math_013_2.location = (300.0, 140.0)
        math_012_2.location = (300.0, 300.0)
        math_014_2.location = (300.0, -20.0)
        math_017_2.location = (620.0, 280.0)
        math_020_2.location = (920.0, 360.0)
        math_018_2.location = (920.0, 200.0)
        separate_color_004_2.location = (-60.0, 80.0)
        reroute_022_1.location = (-640.0, -180.0)
        reroute_101_1.location = (760.0, 300.0)
        reroute_099_1.location = (1060.0, 380.0)
        reroute_105_1.location = (100.0, 100.0)
        reroute_103_1.location = (440.0, 320.0)
        reroute_100_1.location = (920.0, 380.0)
        reroute_102_1.location = (620.0, 300.0)
        reroute_104_1.location = (300.0, 320.0)
        combine_color_003_2.location = (-580.0, -280.0)
        reroute_025_2.location = (-580.0, -260.0)
        reroute_008_1.location = (-780.0, -180.0)
        reroute_106_1.location = (-60.0, 100.0)
        reroute_011_1.location = (-780.0, -160.0)
        reroute_014_1.location = (-780.0, -140.0)
        reroute_111_1.location = (-780.0, -120.0)
        reroute_023_1.location = (-640.0, -160.0)
        reroute_024_2.location = (-640.0, -140.0)
        reroute_110_1.location = (-640.0, -120.0)
        reroute_027_2.location = (-580.0, -240.0)
        reroute_028_2.location = (-440.0, -240.0)
        reroute_006_1.location = (-380.0, -240.0)
        reroute_007_1.location = (-380.0, -220.0)
        reroute_031_2.location = (-440.0, -220.0)
        reroute_030_2.location = (-580.0, -220.0)
        reroute_107_1.location = (-380.0, -200.0)
        reroute_108_1.location = (-440.0, -200.0)
        reroute_109_1.location = (-580.0, -200.0)
        combine_color_006_1.location = (2600.0, 380.0)
        reroute_088_1.location = (2140.0, 260.0)
        reroute_093_1.location = (2140.0, 280.0)
        reroute_087_1.location = (2000.0, 260.0)
        reroute_094_1.location = (2000.0, 280.0)
        reroute_098_1.location = (1160.0, 320.0)
        reroute_097_1.location = (1300.0, 320.0)
        reroute_096_1.location = (1380.0, 240.0)
        reroute_095_1.location = (1520.0, 240.0)
        math_028.location = (2320.0, 300.0)
        separate_color_010_1.location = (2000.0, 240.0)
        reroute_029_2.location = (1740.0, 160.0)
        math_015_2.location = (620.0, 120.0)
        math_016_2.location = (620.0, -40.0)
        math_019_2.location = (920.0, 40.0)
        separate_color_008_1.location = (920.0, -120.0)
        math_029.location = (2320.0, 140.0)
        group_output_4.location = (3160.0, 380.0)
        mix.location = (2800.0, 660.0)
        reroute_003_2.location = (-980.0, -600.0)
        reroute_048_2.location = (-1120.0, -600.0)
        reroute_053_2.location = (-980.0, -620.0)
        reroute_054_2.location = (-1120.0, -620.0)
        reroute_069_2.location = (-980.0, -640.0)
        reroute_070_2.location = (-1120.0, -640.0)
        reroute_051_2.location = (-640.0, -680.0)
        reroute_067_2.location = (-640.0, -700.0)
        reroute_052_2.location = (-780.0, -680.0)
        reroute_068_2.location = (-780.0, -700.0)
        reroute_050_2.location = (-60.0, -560.0)
        reroute_066_2.location = (-60.0, -580.0)
        reroute_042_2.location = (80.0, -560.0)
        reroute_065_2.location = (80.0, -580.0)
        reroute_039_2.location = (620.0, -200.0)
        reroute_040_2.location = (620.0, -220.0)
        reroute_041_2.location = (620.0, -240.0)
        reroute_049_2.location = (620.0, -260.0)
        reroute_064_2.location = (620.0, -280.0)
        reroute_034_2.location = (760.0, -220.0)
        reroute_035_2.location = (760.0, -240.0)
        reroute_033_2.location = (760.0, -200.0)
        reroute_043_2.location = (760.0, -260.0)
        reroute_063_2.location = (760.0, -280.0)
        reroute_036_2.location = (440.0, -180.0)
        reroute_037_2.location = (440.0, -200.0)
        reroute_038_2.location = (440.0, -220.0)
        reroute_062_2.location = (1060.0, -280.0)
        reroute_055_2.location = (920.0, -280.0)
        reroute_059_2.location = (1380.0, 60.0)
        reroute_056_2.location = (2140.0, 80.0)
        reroute_089_1.location = (2320.0, 480.0)
        reroute_092_1.location = (2320.0, 500.0)
        math_027_2.location = (2320.0, 460.0)
        reroute_090_1.location = (2460.0, 480.0)
        reroute_072_2.location = (-1120.0, -660.0)
        reroute_074_2.location = (-780.0, -720.0)
        reroute_076_1.location = (-60.0, -600.0)
        reroute_078_2.location = (620.0, -300.0)
        reroute_080_1.location = (920.0, -300.0)
        reroute_091_1.location = (2460.0, 500.0)
        reroute_057_2.location = (2000.0, 80.0)
        reroute_058_2.location = (1520.0, 60.0)
        math_025_3.location = (1260.0, -280.0)
        math_024_3.location = (1480.0, -180.0)
        reroute_071_2.location = (-980.0, -660.0)
        reroute_073_2.location = (-640.0, -720.0)
        reroute_075_2.location = (80.0, -600.0)
        reroute_077_2.location = (760.0, -300.0)
        reroute_079_1.location = (1060.0, -300.0)
        reroute_061_2.location = (1160.0, -200.0)
        reroute_060_2.location = (1300.0, -200.0)
        reroute_082.location = (1160.0, -220.0)
        reroute_081_1.location = (1300.0, -220.0)
        reroute_083_1.location = (1520.0, 40.0)
        math_023_2.location = (1160.0, -20.0)
        math_022_2.location = (1160.0, 140.0)
        math_021_2.location = (1160.0, 300.0)
        combine_color_004_2.location = (1380.0, 220.0)
        group_input_4.location = (-3540.0, -380.0)
        mix_001.location = (1680.0, 40.0)
        reroute_084_1.location = (1380.0, 40.0)

        #Set dimensions
        separate_color_3.width, separate_color_3.height = 140.0, 100.0
        math_001_3.width, math_001_3.height = 140.0, 100.0
        math_002_3.width, math_002_3.height = 140.0, 100.0
        math_3.width, math_3.height = 140.0, 100.0
        combine_color_2.width, combine_color_2.height = 140.0, 100.0
        math_004_3.width, math_004_3.height = 140.0, 100.0
        math_003_3.width, math_003_3.height = 140.0, 100.0
        math_005_3.width, math_005_3.height = 140.0, 100.0
        separate_color_001_3.width, separate_color_001_3.height = 140.0, 100.0
        reroute_001_3.width, reroute_001_3.height = 16.0, 100.0
        reroute_3.width, reroute_3.height = 16.0, 100.0
        reroute_045_2.width, reroute_045_2.height = 16.0, 100.0
        reroute_046_2.width, reroute_046_2.height = 16.0, 100.0
        reroute_021_1.width, reroute_021_1.height = 16.0, 100.0
        reroute_120.width, reroute_120.height = 16.0, 100.0
        reroute_122.width, reroute_122.height = 16.0, 100.0
        reroute_124.width, reroute_124.height = 16.0, 100.0
        reroute_010_1.width, reroute_010_1.height = 16.0, 100.0
        reroute_119.width, reroute_119.height = 16.0, 100.0
        reroute_118.width, reroute_118.height = 16.0, 100.0
        reroute_125.width, reroute_125.height = 16.0, 100.0
        reroute_123.width, reroute_123.height = 16.0, 100.0
        reroute_121.width, reroute_121.height = 16.0, 100.0
        combine_color_001_2.width, combine_color_001_2.height = 140.0, 100.0
        reroute_018_1.width, reroute_018_1.height = 16.0, 100.0
        reroute_002_2.width, reroute_002_2.height = 16.0, 100.0
        reroute_047_2.width, reroute_047_2.height = 16.0, 100.0
        separate_color_002_2.width, separate_color_002_2.height = 140.0, 100.0
        reroute_009_1.width, reroute_009_1.height = 16.0, 100.0
        reroute_032_2.width, reroute_032_2.height = 16.0, 100.0
        reroute_117.width, reroute_117.height = 16.0, 100.0
        reroute_116.width, reroute_116.height = 16.0, 100.0
        reroute_017_1.width, reroute_017_1.height = 16.0, 100.0
        reroute_115.width, reroute_115.height = 16.0, 100.0
        math_007_3.width, math_007_3.height = 140.0, 100.0
        math_006_3.width, math_006_3.height = 140.0, 100.0
        math_008_3.width, math_008_3.height = 140.0, 100.0
        reroute_012_1.width, reroute_012_1.height = 16.0, 100.0
        reroute_019_1.width, reroute_019_1.height = 16.0, 100.0
        combine_color_002_2.width, combine_color_002_2.height = 140.0, 100.0
        separate_color_003_2.width, separate_color_003_2.height = 140.0, 100.0
        reroute_013_1.width, reroute_013_1.height = 16.0, 100.0
        reroute_016_1.width, reroute_016_1.height = 16.0, 100.0
        reroute_114.width, reroute_114.height = 16.0, 100.0
        reroute_015_1.width, reroute_015_1.height = 16.0, 100.0
        reroute_113.width, reroute_113.height = 16.0, 100.0
        reroute_020_1.width, reroute_020_1.height = 16.0, 100.0
        reroute_112_1.width, reroute_112_1.height = 16.0, 100.0
        math_010_3.width, math_010_3.height = 140.0, 100.0
        math_009_3.width, math_009_3.height = 140.0, 100.0
        math_011_2.width, math_011_2.height = 140.0, 100.0
        reroute_026_2.width, reroute_026_2.height = 16.0, 100.0
        reroute_005_1.width, reroute_005_1.height = 16.0, 100.0
        reroute_004_2.width, reroute_004_2.height = 16.0, 100.0
        separate_color_005_2.width, separate_color_005_2.height = 140.0, 100.0
        separate_color_006_2.width, separate_color_006_2.height = 140.0, 100.0
        separate_color_007_2.width, separate_color_007_2.height = 140.0, 100.0
        math_013_2.width, math_013_2.height = 140.0, 100.0
        math_012_2.width, math_012_2.height = 140.0, 100.0
        math_014_2.width, math_014_2.height = 140.0, 100.0
        math_017_2.width, math_017_2.height = 140.0, 100.0
        math_020_2.width, math_020_2.height = 140.0, 100.0
        math_018_2.width, math_018_2.height = 140.0, 100.0
        separate_color_004_2.width, separate_color_004_2.height = 140.0, 100.0
        reroute_022_1.width, reroute_022_1.height = 16.0, 100.0
        reroute_101_1.width, reroute_101_1.height = 16.0, 100.0
        reroute_099_1.width, reroute_099_1.height = 16.0, 100.0
        reroute_105_1.width, reroute_105_1.height = 16.0, 100.0
        reroute_103_1.width, reroute_103_1.height = 16.0, 100.0
        reroute_100_1.width, reroute_100_1.height = 16.0, 100.0
        reroute_102_1.width, reroute_102_1.height = 16.0, 100.0
        reroute_104_1.width, reroute_104_1.height = 16.0, 100.0
        combine_color_003_2.width, combine_color_003_2.height = 140.0, 100.0
        reroute_025_2.width, reroute_025_2.height = 16.0, 100.0
        reroute_008_1.width, reroute_008_1.height = 16.0, 100.0
        reroute_106_1.width, reroute_106_1.height = 16.0, 100.0
        reroute_011_1.width, reroute_011_1.height = 16.0, 100.0
        reroute_014_1.width, reroute_014_1.height = 16.0, 100.0
        reroute_111_1.width, reroute_111_1.height = 16.0, 100.0
        reroute_023_1.width, reroute_023_1.height = 16.0, 100.0
        reroute_024_2.width, reroute_024_2.height = 16.0, 100.0
        reroute_110_1.width, reroute_110_1.height = 16.0, 100.0
        reroute_027_2.width, reroute_027_2.height = 16.0, 100.0
        reroute_028_2.width, reroute_028_2.height = 16.0, 100.0
        reroute_006_1.width, reroute_006_1.height = 16.0, 100.0
        reroute_007_1.width, reroute_007_1.height = 16.0, 100.0
        reroute_031_2.width, reroute_031_2.height = 16.0, 100.0
        reroute_030_2.width, reroute_030_2.height = 16.0, 100.0
        reroute_107_1.width, reroute_107_1.height = 16.0, 100.0
        reroute_108_1.width, reroute_108_1.height = 16.0, 100.0
        reroute_109_1.width, reroute_109_1.height = 16.0, 100.0
        combine_color_006_1.width, combine_color_006_1.height = 140.0, 100.0
        reroute_088_1.width, reroute_088_1.height = 16.0, 100.0
        reroute_093_1.width, reroute_093_1.height = 16.0, 100.0
        reroute_087_1.width, reroute_087_1.height = 16.0, 100.0
        reroute_094_1.width, reroute_094_1.height = 16.0, 100.0
        reroute_098_1.width, reroute_098_1.height = 16.0, 100.0
        reroute_097_1.width, reroute_097_1.height = 16.0, 100.0
        reroute_096_1.width, reroute_096_1.height = 16.0, 100.0
        reroute_095_1.width, reroute_095_1.height = 16.0, 100.0
        math_028.width, math_028.height = 140.0, 100.0
        separate_color_010_1.width, separate_color_010_1.height = 140.0, 100.0
        reroute_029_2.width, reroute_029_2.height = 16.0, 100.0
        math_015_2.width, math_015_2.height = 140.0, 100.0
        math_016_2.width, math_016_2.height = 140.0, 100.0
        math_019_2.width, math_019_2.height = 140.0, 100.0
        separate_color_008_1.width, separate_color_008_1.height = 140.0, 100.0
        math_029.width, math_029.height = 140.0, 100.0
        group_output_4.width, group_output_4.height = 140.0, 100.0
        mix.width, mix.height = 140.0, 100.0
        reroute_003_2.width, reroute_003_2.height = 16.0, 100.0
        reroute_048_2.width, reroute_048_2.height = 16.0, 100.0
        reroute_053_2.width, reroute_053_2.height = 16.0, 100.0
        reroute_054_2.width, reroute_054_2.height = 16.0, 100.0
        reroute_069_2.width, reroute_069_2.height = 16.0, 100.0
        reroute_070_2.width, reroute_070_2.height = 16.0, 100.0
        reroute_051_2.width, reroute_051_2.height = 16.0, 100.0
        reroute_067_2.width, reroute_067_2.height = 16.0, 100.0
        reroute_052_2.width, reroute_052_2.height = 16.0, 100.0
        reroute_068_2.width, reroute_068_2.height = 16.0, 100.0
        reroute_050_2.width, reroute_050_2.height = 16.0, 100.0
        reroute_066_2.width, reroute_066_2.height = 16.0, 100.0
        reroute_042_2.width, reroute_042_2.height = 16.0, 100.0
        reroute_065_2.width, reroute_065_2.height = 16.0, 100.0
        reroute_039_2.width, reroute_039_2.height = 16.0, 100.0
        reroute_040_2.width, reroute_040_2.height = 16.0, 100.0
        reroute_041_2.width, reroute_041_2.height = 16.0, 100.0
        reroute_049_2.width, reroute_049_2.height = 16.0, 100.0
        reroute_064_2.width, reroute_064_2.height = 16.0, 100.0
        reroute_034_2.width, reroute_034_2.height = 16.0, 100.0
        reroute_035_2.width, reroute_035_2.height = 16.0, 100.0
        reroute_033_2.width, reroute_033_2.height = 16.0, 100.0
        reroute_043_2.width, reroute_043_2.height = 16.0, 100.0
        reroute_063_2.width, reroute_063_2.height = 16.0, 100.0
        reroute_036_2.width, reroute_036_2.height = 16.0, 100.0
        reroute_037_2.width, reroute_037_2.height = 16.0, 100.0
        reroute_038_2.width, reroute_038_2.height = 16.0, 100.0
        reroute_062_2.width, reroute_062_2.height = 16.0, 100.0
        reroute_055_2.width, reroute_055_2.height = 16.0, 100.0
        reroute_059_2.width, reroute_059_2.height = 16.0, 100.0
        reroute_056_2.width, reroute_056_2.height = 16.0, 100.0
        reroute_089_1.width, reroute_089_1.height = 16.0, 100.0
        reroute_092_1.width, reroute_092_1.height = 16.0, 100.0
        math_027_2.width, math_027_2.height = 140.0, 100.0
        reroute_090_1.width, reroute_090_1.height = 16.0, 100.0
        reroute_072_2.width, reroute_072_2.height = 16.0, 100.0
        reroute_074_2.width, reroute_074_2.height = 16.0, 100.0
        reroute_076_1.width, reroute_076_1.height = 16.0, 100.0
        reroute_078_2.width, reroute_078_2.height = 16.0, 100.0
        reroute_080_1.width, reroute_080_1.height = 16.0, 100.0
        reroute_091_1.width, reroute_091_1.height = 16.0, 100.0
        reroute_057_2.width, reroute_057_2.height = 16.0, 100.0
        reroute_058_2.width, reroute_058_2.height = 16.0, 100.0
        math_025_3.width, math_025_3.height = 140.0, 100.0
        math_024_3.width, math_024_3.height = 140.0, 100.0
        reroute_071_2.width, reroute_071_2.height = 16.0, 100.0
        reroute_073_2.width, reroute_073_2.height = 16.0, 100.0
        reroute_075_2.width, reroute_075_2.height = 16.0, 100.0
        reroute_077_2.width, reroute_077_2.height = 16.0, 100.0
        reroute_079_1.width, reroute_079_1.height = 16.0, 100.0
        reroute_061_2.width, reroute_061_2.height = 16.0, 100.0
        reroute_060_2.width, reroute_060_2.height = 16.0, 100.0
        reroute_082.width, reroute_082.height = 16.0, 100.0
        reroute_081_1.width, reroute_081_1.height = 16.0, 100.0
        reroute_083_1.width, reroute_083_1.height = 16.0, 100.0
        math_023_2.width, math_023_2.height = 140.0, 100.0
        math_022_2.width, math_022_2.height = 140.0, 100.0
        math_021_2.width, math_021_2.height = 140.0, 100.0
        combine_color_004_2.width, combine_color_004_2.height = 140.0, 100.0
        group_input_4.width, group_input_4.height = 140.0, 100.0
        mix_001.width, mix_001.height = 140.0, 100.0
        reroute_084_1.width, reroute_084_1.height = 16.0, 100.0

        #initialize nodegroup_003 links
        #reroute_045_2.Output -> math_001_3.Value
        nodegroup_003.links.new(reroute_045_2.outputs[0], math_001_3.inputs[1])
        #separate_color_003_2.Red -> math_010_3.Value
        nodegroup_003.links.new(separate_color_003_2.outputs[0], math_010_3.inputs[0])
        #separate_color_003_2.Blue -> math_011_2.Value
        nodegroup_003.links.new(separate_color_003_2.outputs[2], math_011_2.inputs[0])
        #reroute_048_2.Output -> reroute_003_2.Input
        nodegroup_003.links.new(reroute_048_2.outputs[0], reroute_003_2.inputs[0])
        #math_3.Value -> combine_color_2.Red
        nodegroup_003.links.new(math_3.outputs[0], combine_color_2.inputs[0])
        #reroute_029_2.Output -> separate_color_010_1.Color
        nodegroup_003.links.new(reroute_029_2.outputs[0], separate_color_010_1.inputs[0])
        #math_001_3.Value -> combine_color_2.Green
        nodegroup_003.links.new(math_001_3.outputs[0], combine_color_2.inputs[1])
        #reroute_028_2.Output -> reroute_006_1.Input
        nodegroup_003.links.new(reroute_028_2.outputs[0], reroute_006_1.inputs[0])
        #math_019_2.Value -> math_023_2.Value
        nodegroup_003.links.new(math_019_2.outputs[0], math_023_2.inputs[0])
        #reroute_013_1.Output -> reroute_019_1.Input
        nodegroup_003.links.new(reroute_013_1.outputs[0], reroute_019_1.inputs[0])
        #math_002_3.Value -> combine_color_2.Blue
        nodegroup_003.links.new(math_002_3.outputs[0], combine_color_2.inputs[2])
        #math_003_3.Value -> combine_color_001_2.Green
        nodegroup_003.links.new(math_003_3.outputs[0], combine_color_001_2.inputs[1])
        #reroute_068_2.Output -> reroute_067_2.Input
        nodegroup_003.links.new(reroute_068_2.outputs[0], reroute_067_2.inputs[0])
        #math_004_3.Value -> combine_color_001_2.Red
        nodegroup_003.links.new(math_004_3.outputs[0], combine_color_001_2.inputs[0])
        #math_005_3.Value -> combine_color_001_2.Blue
        nodegroup_003.links.new(math_005_3.outputs[0], combine_color_001_2.inputs[2])
        #reroute_061_2.Output -> reroute_060_2.Input
        nodegroup_003.links.new(reroute_061_2.outputs[0], reroute_060_2.inputs[0])
        #math_008_3.Value -> combine_color_002_2.Blue
        nodegroup_003.links.new(math_008_3.outputs[0], combine_color_002_2.inputs[2])
        #reroute_097_1.Output -> reroute_096_1.Input
        nodegroup_003.links.new(reroute_097_1.outputs[0], reroute_096_1.inputs[0])
        #math_006_3.Value -> combine_color_002_2.Green
        nodegroup_003.links.new(math_006_3.outputs[0], combine_color_002_2.inputs[1])
        #reroute_039_2.Output -> reroute_033_2.Input
        nodegroup_003.links.new(reroute_039_2.outputs[0], reroute_033_2.inputs[0])
        #reroute_115.Output -> reroute_114.Input
        nodegroup_003.links.new(reroute_115.outputs[0], reroute_114.inputs[0])
        #math_007_3.Value -> combine_color_002_2.Red
        nodegroup_003.links.new(math_007_3.outputs[0], combine_color_002_2.inputs[0])
        #math_009_3.Value -> combine_color_003_2.Green
        nodegroup_003.links.new(math_009_3.outputs[0], combine_color_003_2.inputs[1])
        #reroute_045_2.Output -> math_3.Value
        nodegroup_003.links.new(reroute_045_2.outputs[0], math_3.inputs[1])
        #combine_color_003_2.Color -> reroute_004_2.Input
        nodegroup_003.links.new(combine_color_003_2.outputs[0], reroute_004_2.inputs[0])
        #math_010_3.Value -> combine_color_003_2.Red
        nodegroup_003.links.new(math_010_3.outputs[0], combine_color_003_2.inputs[0])
        #reroute_032_2.Output -> reroute_018_1.Input
        nodegroup_003.links.new(reroute_032_2.outputs[0], reroute_018_1.inputs[0])
        #reroute_110_1.Output -> reroute_109_1.Input
        nodegroup_003.links.new(reroute_110_1.outputs[0], reroute_109_1.inputs[0])
        #math_011_2.Value -> combine_color_003_2.Blue
        nodegroup_003.links.new(math_011_2.outputs[0], combine_color_003_2.inputs[2])
        #reroute_069_2.Output -> reroute_068_2.Input
        nodegroup_003.links.new(reroute_069_2.outputs[0], reroute_068_2.inputs[0])
        #reroute_015_1.Output -> reroute_020_1.Input
        nodegroup_003.links.new(reroute_015_1.outputs[0], reroute_020_1.inputs[0])
        #reroute_088_1.Output -> reroute_089_1.Input
        nodegroup_003.links.new(reroute_088_1.outputs[0], reroute_089_1.inputs[0])
        #reroute_031_2.Output -> reroute_007_1.Input
        nodegroup_003.links.new(reroute_031_2.outputs[0], reroute_007_1.inputs[0])
        #reroute_117.Output -> reroute_116.Input
        nodegroup_003.links.new(reroute_117.outputs[0], reroute_116.inputs[0])
        #separate_color_006_2.Green -> reroute_037_2.Input
        nodegroup_003.links.new(separate_color_006_2.outputs[1], reroute_037_2.inputs[0])
        #reroute_010_1.Output -> reroute_021_1.Input
        nodegroup_003.links.new(reroute_010_1.outputs[0], reroute_021_1.inputs[0])
        #combine_color_002_2.Color -> reroute_008_1.Input
        nodegroup_003.links.new(combine_color_002_2.outputs[0], reroute_008_1.inputs[0])
        #reroute_089_1.Output -> reroute_090_1.Input
        nodegroup_003.links.new(reroute_089_1.outputs[0], reroute_090_1.inputs[0])
        #reroute_003_2.Output -> math_011_2.Value
        nodegroup_003.links.new(reroute_003_2.outputs[0], math_011_2.inputs[1])
        #reroute_018_1.Output -> reroute_017_1.Input
        nodegroup_003.links.new(reroute_018_1.outputs[0], reroute_017_1.inputs[0])
        #reroute_011_1.Output -> reroute_023_1.Input
        nodegroup_003.links.new(reroute_011_1.outputs[0], reroute_023_1.inputs[0])
        #reroute_019_1.Output -> reroute_011_1.Input
        nodegroup_003.links.new(reroute_019_1.outputs[0], reroute_011_1.inputs[0])
        #combine_color_001_2.Color -> reroute_009_1.Input
        nodegroup_003.links.new(combine_color_001_2.outputs[0], reroute_009_1.inputs[0])
        #reroute_022_1.Output -> reroute_025_2.Input
        nodegroup_003.links.new(reroute_022_1.outputs[0], reroute_025_2.inputs[0])
        #reroute_008_1.Output -> reroute_022_1.Input
        nodegroup_003.links.new(reroute_008_1.outputs[0], reroute_022_1.inputs[0])
        #reroute_042_2.Output -> reroute_049_2.Input
        nodegroup_003.links.new(reroute_042_2.outputs[0], reroute_049_2.inputs[0])
        #reroute_023_1.Output -> reroute_027_2.Input
        nodegroup_003.links.new(reroute_023_1.outputs[0], reroute_027_2.inputs[0])
        #reroute_111_1.Output -> reroute_110_1.Input
        nodegroup_003.links.new(reroute_111_1.outputs[0], reroute_110_1.inputs[0])
        #reroute_001_3.Output -> math_004_3.Value
        nodegroup_003.links.new(reroute_001_3.outputs[0], math_004_3.inputs[1])
        #reroute_095_1.Output -> reroute_094_1.Input
        nodegroup_003.links.new(reroute_095_1.outputs[0], reroute_094_1.inputs[0])
        #reroute_024_2.Output -> reroute_030_2.Input
        nodegroup_003.links.new(reroute_024_2.outputs[0], reroute_030_2.inputs[0])
        #reroute_017_1.Output -> reroute_016_1.Input
        nodegroup_003.links.new(reroute_017_1.outputs[0], reroute_016_1.inputs[0])
        #reroute_026_2.Output -> reroute_005_1.Input
        nodegroup_003.links.new(reroute_026_2.outputs[0], reroute_005_1.inputs[0])
        #combine_color_004_2.Color -> reroute_029_2.Input
        nodegroup_003.links.new(combine_color_004_2.outputs[0], reroute_029_2.inputs[0])
        #reroute_021_1.Output -> reroute_032_2.Input
        nodegroup_003.links.new(reroute_021_1.outputs[0], reroute_032_2.inputs[0])
        #reroute_007_1.Output -> separate_color_004_2.Color
        nodegroup_003.links.new(reroute_007_1.outputs[0], separate_color_004_2.inputs[0])
        #reroute_006_1.Output -> separate_color_005_2.Color
        nodegroup_003.links.new(reroute_006_1.outputs[0], separate_color_005_2.inputs[0])
        #reroute_025_2.Output -> reroute_026_2.Input
        nodegroup_003.links.new(reroute_025_2.outputs[0], reroute_026_2.inputs[0])
        #reroute_050_2.Output -> reroute_042_2.Input
        nodegroup_003.links.new(reroute_050_2.outputs[0], reroute_042_2.inputs[0])
        #reroute_005_1.Output -> separate_color_006_2.Color
        nodegroup_003.links.new(reroute_005_1.outputs[0], separate_color_006_2.inputs[0])
        #combine_color_2.Color -> reroute_010_1.Input
        nodegroup_003.links.new(combine_color_2.outputs[0], reroute_010_1.inputs[0])
        #reroute_020_1.Output -> reroute_014_1.Input
        nodegroup_003.links.new(reroute_020_1.outputs[0], reroute_014_1.inputs[0])
        #reroute_103_1.Output -> reroute_102_1.Input
        nodegroup_003.links.new(reroute_103_1.outputs[0], reroute_102_1.inputs[0])
        #separate_color_004_2.Red -> math_012_2.Value
        nodegroup_003.links.new(separate_color_004_2.outputs[0], math_012_2.inputs[0])
        #separate_color_004_2.Green -> math_013_2.Value
        nodegroup_003.links.new(separate_color_004_2.outputs[1], math_013_2.inputs[0])
        #reroute_116.Output -> reroute_115.Input
        nodegroup_003.links.new(reroute_116.outputs[0], reroute_115.inputs[0])
        #separate_color_004_2.Blue -> math_014_2.Value
        nodegroup_003.links.new(separate_color_004_2.outputs[2], math_014_2.inputs[0])
        #separate_color_005_2.Red -> math_012_2.Value
        nodegroup_003.links.new(separate_color_005_2.outputs[0], math_012_2.inputs[1])
        #combine_color_006_1.Color -> mix.B
        nodegroup_003.links.new(combine_color_006_1.outputs[0], mix.inputs[7])
        #reroute_107_1.Output -> reroute_106_1.Input
        nodegroup_003.links.new(reroute_107_1.outputs[0], reroute_106_1.inputs[0])
        #reroute_053_2.Output -> reroute_052_2.Input
        nodegroup_003.links.new(reroute_053_2.outputs[0], reroute_052_2.inputs[0])
        #reroute_012_1.Output -> reroute_013_1.Input
        nodegroup_003.links.new(reroute_012_1.outputs[0], reroute_013_1.inputs[0])
        #reroute_067_2.Output -> reroute_066_2.Input
        nodegroup_003.links.new(reroute_067_2.outputs[0], reroute_066_2.inputs[0])
        #separate_color_005_2.Blue -> math_014_2.Value
        nodegroup_003.links.new(separate_color_005_2.outputs[2], math_014_2.inputs[1])
        #math_014_2.Value -> math_016_2.Value
        nodegroup_003.links.new(math_014_2.outputs[0], math_016_2.inputs[0])
        #math_012_2.Value -> math_017_2.Value
        nodegroup_003.links.new(math_012_2.outputs[0], math_017_2.inputs[0])
        #math_013_2.Value -> math_015_2.Value
        nodegroup_003.links.new(math_013_2.outputs[0], math_015_2.inputs[0])
        #reroute_016_1.Output -> reroute_015_1.Input
        nodegroup_003.links.new(reroute_016_1.outputs[0], reroute_015_1.inputs[0])
        #reroute_124.Output -> reroute_123.Input
        nodegroup_003.links.new(reroute_124.outputs[0], reroute_123.inputs[0])
        #math_015_2.Value -> math_018_2.Value
        nodegroup_003.links.new(math_015_2.outputs[0], math_018_2.inputs[0])
        #math_017_2.Value -> math_020_2.Value
        nodegroup_003.links.new(math_017_2.outputs[0], math_020_2.inputs[0])
        #reroute_125.Output -> reroute_124.Input
        nodegroup_003.links.new(reroute_125.outputs[0], reroute_124.inputs[0])
        #math_016_2.Value -> math_019_2.Value
        nodegroup_003.links.new(math_016_2.outputs[0], math_019_2.inputs[0])
        #reroute_114.Output -> reroute_113.Input
        nodegroup_003.links.new(reroute_114.outputs[0], reroute_113.inputs[0])
        #math_028.Value -> combine_color_006_1.Green
        nodegroup_003.links.new(math_028.outputs[0], combine_color_006_1.inputs[1])
        #reroute_064_2.Output -> reroute_063_2.Input
        nodegroup_003.links.new(reroute_064_2.outputs[0], reroute_063_2.inputs[0])
        #reroute_113.Output -> reroute_112_1.Input
        nodegroup_003.links.new(reroute_113.outputs[0], reroute_112_1.inputs[0])
        #reroute_092_1.Output -> reroute_091_1.Input
        nodegroup_003.links.new(reroute_092_1.outputs[0], reroute_091_1.inputs[0])
        #reroute_035_2.Output -> math_019_2.Value
        nodegroup_003.links.new(reroute_035_2.outputs[0], math_019_2.inputs[1])
        #reroute_119.Output -> reroute_118.Input
        nodegroup_003.links.new(reroute_119.outputs[0], reroute_118.inputs[0])
        #separate_color_006_2.Red -> reroute_036_2.Input
        nodegroup_003.links.new(separate_color_006_2.outputs[0], reroute_036_2.inputs[0])
        #reroute_108_1.Output -> reroute_107_1.Input
        nodegroup_003.links.new(reroute_108_1.outputs[0], reroute_107_1.inputs[0])
        #reroute_100_1.Output -> reroute_099_1.Input
        nodegroup_003.links.new(reroute_100_1.outputs[0], reroute_099_1.inputs[0])
        #separate_color_010_1.Blue -> math_029.Value
        nodegroup_003.links.new(separate_color_010_1.outputs[2], math_029.inputs[0])
        #reroute_036_2.Output -> math_017_2.Value
        nodegroup_003.links.new(reroute_036_2.outputs[0], math_017_2.inputs[1])
        #separate_color_006_2.Blue -> reroute_038_2.Input
        nodegroup_003.links.new(separate_color_006_2.outputs[2], reroute_038_2.inputs[0])
        #reroute_109_1.Output -> reroute_108_1.Input
        nodegroup_003.links.new(reroute_109_1.outputs[0], reroute_108_1.inputs[0])
        #math_029.Value -> combine_color_006_1.Blue
        nodegroup_003.links.new(math_029.outputs[0], combine_color_006_1.inputs[2])
        #reroute_038_2.Output -> math_016_2.Value
        nodegroup_003.links.new(reroute_038_2.outputs[0], math_016_2.inputs[1])
        #separate_color_007_2.Red -> reroute_039_2.Input
        nodegroup_003.links.new(separate_color_007_2.outputs[0], reroute_039_2.inputs[0])
        #reroute_056_2.Output -> math_028.Value
        nodegroup_003.links.new(reroute_056_2.outputs[0], math_028.inputs[1])
        #separate_color_007_2.Green -> reroute_040_2.Input
        nodegroup_003.links.new(separate_color_007_2.outputs[1], reroute_040_2.inputs[0])
        #reroute_029_2.Output -> reroute_087_1.Input
        nodegroup_003.links.new(reroute_029_2.outputs[0], reroute_087_1.inputs[0])
        #separate_color_007_2.Blue -> reroute_041_2.Input
        nodegroup_003.links.new(separate_color_007_2.outputs[2], reroute_041_2.inputs[0])
        #reroute_102_1.Output -> reroute_101_1.Input
        nodegroup_003.links.new(reroute_102_1.outputs[0], reroute_101_1.inputs[0])
        #reroute_040_2.Output -> reroute_034_2.Input
        nodegroup_003.links.new(reroute_040_2.outputs[0], reroute_034_2.inputs[0])
        #reroute_041_2.Output -> reroute_035_2.Input
        nodegroup_003.links.new(reroute_041_2.outputs[0], reroute_035_2.inputs[0])
        #reroute_043_2.Output -> separate_color_008_1.Color
        nodegroup_003.links.new(reroute_043_2.outputs[0], separate_color_008_1.inputs[0])
        #separate_color_002_2.Red -> math_007_3.Value
        nodegroup_003.links.new(separate_color_002_2.outputs[0], math_007_3.inputs[0])
        #separate_color_010_1.Red -> math_027_2.Value
        nodegroup_003.links.new(separate_color_010_1.outputs[0], math_027_2.inputs[0])
        #reroute_106_1.Output -> reroute_105_1.Input
        nodegroup_003.links.new(reroute_106_1.outputs[0], reroute_105_1.inputs[0])
        #reroute_033_2.Output -> math_020_2.Value
        nodegroup_003.links.new(reroute_033_2.outputs[0], math_020_2.inputs[1])
        #reroute_049_2.Output -> reroute_043_2.Input
        nodegroup_003.links.new(reroute_049_2.outputs[0], reroute_043_2.inputs[0])
        #reroute_093_1.Output -> reroute_092_1.Input
        nodegroup_003.links.new(reroute_093_1.outputs[0], reroute_092_1.inputs[0])
        #math_020_2.Value -> math_021_2.Value
        nodegroup_003.links.new(math_020_2.outputs[0], math_021_2.inputs[0])
        #reroute_030_2.Output -> reroute_031_2.Input
        nodegroup_003.links.new(reroute_030_2.outputs[0], reroute_031_2.inputs[0])
        #reroute_094_1.Output -> reroute_093_1.Input
        nodegroup_003.links.new(reroute_094_1.outputs[0], reroute_093_1.inputs[0])
        #math_018_2.Value -> math_022_2.Value
        nodegroup_003.links.new(math_018_2.outputs[0], math_022_2.inputs[0])
        #reroute_009_1.Output -> reroute_012_1.Input
        nodegroup_003.links.new(reroute_009_1.outputs[0], reroute_012_1.inputs[0])
        #separate_color_008_1.Red -> math_021_2.Value
        nodegroup_003.links.new(separate_color_008_1.outputs[0], math_021_2.inputs[1])
        #reroute_099_1.Output -> reroute_098_1.Input
        nodegroup_003.links.new(reroute_099_1.outputs[0], reroute_098_1.inputs[0])
        #separate_color_008_1.Green -> math_022_2.Value
        nodegroup_003.links.new(separate_color_008_1.outputs[1], math_022_2.inputs[1])
        #reroute_087_1.Output -> reroute_088_1.Input
        nodegroup_003.links.new(reroute_087_1.outputs[0], reroute_088_1.inputs[0])
        #separate_color_008_1.Blue -> math_023_2.Value
        nodegroup_003.links.new(separate_color_008_1.outputs[2], math_023_2.inputs[1])
        #math_022_2.Value -> combine_color_004_2.Green
        nodegroup_003.links.new(math_022_2.outputs[0], combine_color_004_2.inputs[1])
        #reroute_034_2.Output -> math_018_2.Value
        nodegroup_003.links.new(reroute_034_2.outputs[0], math_018_2.inputs[1])
        #reroute_101_1.Output -> reroute_100_1.Input
        nodegroup_003.links.new(reroute_101_1.outputs[0], reroute_100_1.inputs[0])
        #reroute_123.Output -> reroute_122.Input
        nodegroup_003.links.new(reroute_123.outputs[0], reroute_122.inputs[0])
        #reroute_027_2.Output -> reroute_028_2.Input
        nodegroup_003.links.new(reroute_027_2.outputs[0], reroute_028_2.inputs[0])
        #math_021_2.Value -> combine_color_004_2.Red
        nodegroup_003.links.new(math_021_2.outputs[0], combine_color_004_2.inputs[0])
        #reroute_052_2.Output -> reroute_051_2.Input
        nodegroup_003.links.new(reroute_052_2.outputs[0], reroute_051_2.inputs[0])
        #reroute_056_2.Output -> math_027_2.Value
        nodegroup_003.links.new(reroute_056_2.outputs[0], math_027_2.inputs[1])
        #reroute_065_2.Output -> reroute_064_2.Input
        nodegroup_003.links.new(reroute_065_2.outputs[0], reroute_064_2.inputs[0])
        #reroute_096_1.Output -> reroute_095_1.Input
        nodegroup_003.links.new(reroute_096_1.outputs[0], reroute_095_1.inputs[0])
        #separate_color_001_3.Red -> math_004_3.Value
        nodegroup_003.links.new(separate_color_001_3.outputs[0], math_004_3.inputs[0])
        #separate_color_010_1.Green -> math_028.Value
        nodegroup_003.links.new(separate_color_010_1.outputs[1], math_028.inputs[0])
        #reroute_118.Output -> reroute_117.Input
        nodegroup_003.links.new(reroute_118.outputs[0], reroute_117.inputs[0])
        #reroute_060_2.Output -> reroute_059_2.Input
        nodegroup_003.links.new(reroute_060_2.outputs[0], reroute_059_2.inputs[0])
        #reroute_070_2.Output -> reroute_069_2.Input
        nodegroup_003.links.new(reroute_070_2.outputs[0], reroute_069_2.inputs[0])
        #reroute_098_1.Output -> reroute_097_1.Input
        nodegroup_003.links.new(reroute_098_1.outputs[0], reroute_097_1.inputs[0])
        #reroute_3.Output -> reroute_045_2.Input
        nodegroup_003.links.new(reroute_3.outputs[0], reroute_045_2.inputs[0])
        #reroute_051_2.Output -> reroute_050_2.Input
        nodegroup_003.links.new(reroute_051_2.outputs[0], reroute_050_2.inputs[0])
        #reroute_091_1.Output -> mix.Factor
        nodegroup_003.links.new(reroute_091_1.outputs[0], mix.inputs[0])
        #reroute_062_2.Output -> reroute_061_2.Input
        nodegroup_003.links.new(reroute_062_2.outputs[0], reroute_061_2.inputs[0])
        #reroute_063_2.Output -> reroute_055_2.Input
        nodegroup_003.links.new(reroute_063_2.outputs[0], reroute_055_2.inputs[0])
        #reroute_056_2.Output -> math_029.Value
        nodegroup_003.links.new(reroute_056_2.outputs[0], math_029.inputs[1])
        #reroute_090_1.Output -> mix.A
        nodegroup_003.links.new(reroute_090_1.outputs[0], mix.inputs[6])
        #reroute_054_2.Output -> reroute_053_2.Input
        nodegroup_003.links.new(reroute_054_2.outputs[0], reroute_053_2.inputs[0])
        #separate_color_3.Red -> math_3.Value
        nodegroup_003.links.new(separate_color_3.outputs[0], math_3.inputs[0])
        #separate_color_3.Green -> math_001_3.Value
        nodegroup_003.links.new(separate_color_3.outputs[1], math_001_3.inputs[0])
        #separate_color_3.Blue -> math_002_3.Value
        nodegroup_003.links.new(separate_color_3.outputs[2], math_002_3.inputs[0])
        #reroute_057_2.Output -> reroute_056_2.Input
        nodegroup_003.links.new(reroute_057_2.outputs[0], reroute_056_2.inputs[0])
        #reroute_045_2.Output -> math_002_3.Value
        nodegroup_003.links.new(reroute_045_2.outputs[0], math_002_3.inputs[1])
        #reroute_001_3.Output -> math_005_3.Value
        nodegroup_003.links.new(reroute_001_3.outputs[0], math_005_3.inputs[1])
        #reroute_104_1.Output -> reroute_103_1.Input
        nodegroup_003.links.new(reroute_104_1.outputs[0], reroute_103_1.inputs[0])
        #reroute_066_2.Output -> reroute_065_2.Input
        nodegroup_003.links.new(reroute_066_2.outputs[0], reroute_065_2.inputs[0])
        #reroute_001_3.Output -> math_003_3.Value
        nodegroup_003.links.new(reroute_001_3.outputs[0], math_003_3.inputs[1])
        #separate_color_001_3.Green -> math_003_3.Value
        nodegroup_003.links.new(separate_color_001_3.outputs[1], math_003_3.inputs[0])
        #math_023_2.Value -> combine_color_004_2.Blue
        nodegroup_003.links.new(math_023_2.outputs[0], combine_color_004_2.inputs[2])
        #reroute_105_1.Output -> reroute_104_1.Input
        nodegroup_003.links.new(reroute_105_1.outputs[0], reroute_104_1.inputs[0])
        #separate_color_003_2.Green -> math_009_3.Value
        nodegroup_003.links.new(separate_color_003_2.outputs[1], math_009_3.inputs[0])
        #math_027_2.Value -> combine_color_006_1.Red
        nodegroup_003.links.new(math_027_2.outputs[0], combine_color_006_1.inputs[0])
        #separate_color_001_3.Blue -> math_005_3.Value
        nodegroup_003.links.new(separate_color_001_3.outputs[2], math_005_3.inputs[0])
        #reroute_046_2.Output -> reroute_001_3.Input
        nodegroup_003.links.new(reroute_046_2.outputs[0], reroute_001_3.inputs[0])
        #reroute_002_2.Output -> math_008_3.Value
        nodegroup_003.links.new(reroute_002_2.outputs[0], math_008_3.inputs[1])
        #reroute_037_2.Output -> math_015_2.Value
        nodegroup_003.links.new(reroute_037_2.outputs[0], math_015_2.inputs[1])
        #reroute_014_1.Output -> reroute_024_2.Input
        nodegroup_003.links.new(reroute_014_1.outputs[0], reroute_024_2.inputs[0])
        #reroute_002_2.Output -> math_006_3.Value
        nodegroup_003.links.new(reroute_002_2.outputs[0], math_006_3.inputs[1])
        #reroute_121.Output -> reroute_120.Input
        nodegroup_003.links.new(reroute_121.outputs[0], reroute_120.inputs[0])
        #reroute_120.Output -> reroute_119.Input
        nodegroup_003.links.new(reroute_120.outputs[0], reroute_119.inputs[0])
        #reroute_004_2.Output -> separate_color_007_2.Color
        nodegroup_003.links.new(reroute_004_2.outputs[0], separate_color_007_2.inputs[0])
        #separate_color_005_2.Green -> math_013_2.Value
        nodegroup_003.links.new(separate_color_005_2.outputs[1], math_013_2.inputs[1])
        #separate_color_002_2.Green -> math_006_3.Value
        nodegroup_003.links.new(separate_color_002_2.outputs[1], math_006_3.inputs[0])
        #reroute_059_2.Output -> reroute_058_2.Input
        nodegroup_003.links.new(reroute_059_2.outputs[0], reroute_058_2.inputs[0])
        #reroute_112_1.Output -> reroute_111_1.Input
        nodegroup_003.links.new(reroute_112_1.outputs[0], reroute_111_1.inputs[0])
        #reroute_002_2.Output -> math_007_3.Value
        nodegroup_003.links.new(reroute_002_2.outputs[0], math_007_3.inputs[1])
        #separate_color_002_2.Blue -> math_008_3.Value
        nodegroup_003.links.new(separate_color_002_2.outputs[2], math_008_3.inputs[0])
        #reroute_047_2.Output -> reroute_002_2.Input
        nodegroup_003.links.new(reroute_047_2.outputs[0], reroute_002_2.inputs[0])
        #reroute_122.Output -> reroute_121.Input
        nodegroup_003.links.new(reroute_122.outputs[0], reroute_121.inputs[0])
        #reroute_003_2.Output -> math_009_3.Value
        nodegroup_003.links.new(reroute_003_2.outputs[0], math_009_3.inputs[1])
        #reroute_003_2.Output -> math_010_3.Value
        nodegroup_003.links.new(reroute_003_2.outputs[0], math_010_3.inputs[1])
        #reroute_055_2.Output -> reroute_062_2.Input
        nodegroup_003.links.new(reroute_055_2.outputs[0], reroute_062_2.inputs[0])
        #group_input_4.Color -> separate_color_3.Color
        nodegroup_003.links.new(group_input_4.outputs[1], separate_color_3.inputs[0])
        #group_input_4.Input -> reroute_3.Input
        nodegroup_003.links.new(group_input_4.outputs[5], reroute_3.inputs[0])
        #group_input_4.Terrain mask RGB -> reroute_054_2.Input
        nodegroup_003.links.new(group_input_4.outputs[9], reroute_054_2.inputs[0])
        #group_input_4.Enable Hemi AO -> reroute_125.Input
        nodegroup_003.links.new(group_input_4.outputs[0], reroute_125.inputs[0])
        #group_input_4.Input -> reroute_047_2.Input
        nodegroup_003.links.new(group_input_4.outputs[7], reroute_047_2.inputs[0])
        #group_input_4.Input -> reroute_046_2.Input
        nodegroup_003.links.new(group_input_4.outputs[6], reroute_046_2.inputs[0])
        #group_input_4.Color -> separate_color_001_3.Color
        nodegroup_003.links.new(group_input_4.outputs[2], separate_color_001_3.inputs[0])
        #group_input_4.Input -> reroute_048_2.Input
        nodegroup_003.links.new(group_input_4.outputs[8], reroute_048_2.inputs[0])
        #group_input_4.Color -> separate_color_002_2.Color
        nodegroup_003.links.new(group_input_4.outputs[3], separate_color_002_2.inputs[0])
        #group_input_4.Color -> separate_color_003_2.Color
        nodegroup_003.links.new(group_input_4.outputs[4], separate_color_003_2.inputs[0])
        #mix.Result -> group_output_4.Result
        nodegroup_003.links.new(mix.outputs[2], group_output_4.inputs[0])
        #math_025_3.Value -> math_024_3.Value
        nodegroup_003.links.new(math_025_3.outputs[0], math_024_3.inputs[1])
        #reroute_072_2.Output -> reroute_071_2.Input
        nodegroup_003.links.new(reroute_072_2.outputs[0], reroute_071_2.inputs[0])
        #reroute_074_2.Output -> reroute_073_2.Input
        nodegroup_003.links.new(reroute_074_2.outputs[0], reroute_073_2.inputs[0])
        #reroute_076_1.Output -> reroute_075_2.Input
        nodegroup_003.links.new(reroute_076_1.outputs[0], reroute_075_2.inputs[0])
        #reroute_078_2.Output -> reroute_077_2.Input
        nodegroup_003.links.new(reroute_078_2.outputs[0], reroute_077_2.inputs[0])
        #reroute_080_1.Output -> reroute_079_1.Input
        nodegroup_003.links.new(reroute_080_1.outputs[0], reroute_079_1.inputs[0])
        #reroute_082.Output -> reroute_081_1.Input
        nodegroup_003.links.new(reroute_082.outputs[0], reroute_081_1.inputs[0])
        #reroute_084_1.Output -> reroute_083_1.Input
        nodegroup_003.links.new(reroute_084_1.outputs[0], reroute_083_1.inputs[0])
        #reroute_058_2.Output -> mix_001.Factor
        nodegroup_003.links.new(reroute_058_2.outputs[0], mix_001.inputs[0])
        #reroute_081_1.Output -> math_024_3.Value
        nodegroup_003.links.new(reroute_081_1.outputs[0], math_024_3.inputs[0])
        #math_024_3.Value -> mix_001.B
        nodegroup_003.links.new(math_024_3.outputs[0], mix_001.inputs[3])
        #group_input_4.Terrain mask A -> reroute_072_2.Input
        nodegroup_003.links.new(group_input_4.outputs[11], reroute_072_2.inputs[0])
        #group_input_4.Gamma correction -> reroute_070_2.Input
        nodegroup_003.links.new(group_input_4.outputs[10], reroute_070_2.inputs[0])
        #reroute_071_2.Output -> reroute_074_2.Input
        nodegroup_003.links.new(reroute_071_2.outputs[0], reroute_074_2.inputs[0])
        #reroute_073_2.Output -> reroute_076_1.Input
        nodegroup_003.links.new(reroute_073_2.outputs[0], reroute_076_1.inputs[0])
        #reroute_075_2.Output -> reroute_078_2.Input
        nodegroup_003.links.new(reroute_075_2.outputs[0], reroute_078_2.inputs[0])
        #reroute_077_2.Output -> reroute_080_1.Input
        nodegroup_003.links.new(reroute_077_2.outputs[0], reroute_080_1.inputs[0])
        #reroute_079_1.Output -> reroute_082.Input
        nodegroup_003.links.new(reroute_079_1.outputs[0], reroute_082.inputs[0])
        #reroute_081_1.Output -> reroute_084_1.Input
        nodegroup_003.links.new(reroute_081_1.outputs[0], reroute_084_1.inputs[0])
        #reroute_083_1.Output -> mix_001.A
        nodegroup_003.links.new(reroute_083_1.outputs[0], mix_001.inputs[2])
        #mix_001.Result -> reroute_057_2.Input
        nodegroup_003.links.new(mix_001.outputs[0], reroute_057_2.inputs[0])
        return nodegroup_003

    nodegroup_003 = nodegroup_003_node_group()

    #initialize NodeGroup.001 node group
    def TerrainShading_node_group():

        existing = bpy.data.node_groups.get("Terrain Shading")
        if existing is not None:
            return existing
        TerrainShading = bpy.data.node_groups.new(type='ShaderNodeTree', name="Terrain Shading")

        #initialize TerrainShading nodes
        #node Reroute.130
        reroute_130 = TerrainShading.nodes.new("NodeReroute")
        reroute_130.name = "Reroute.130"
        #node Reroute.131
        reroute_131 = TerrainShading.nodes.new("NodeReroute")
        reroute_131.name = "Reroute.131"
        #node Reroute.129
        reroute_129 = TerrainShading.nodes.new("NodeReroute")
        reroute_129.name = "Reroute.129"
        #node Reroute.128
        reroute_128 = TerrainShading.nodes.new("NodeReroute")
        reroute_128.name = "Reroute.128"
        #node Reroute.132
        reroute_132 = TerrainShading.nodes.new("NodeReroute")
        reroute_132.name = "Reroute.132"
        #node Reroute.002
        reroute_002_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_002_3.name = "Reroute.002"
        #node Reroute.001
        reroute_001_4 = TerrainShading.nodes.new("NodeReroute")
        reroute_001_4.name = "Reroute.001"
        #node Reroute
        reroute_4 = TerrainShading.nodes.new("NodeReroute")
        reroute_4.name = "Reroute"
        #node Reroute.008
        reroute_008_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_008_2.name = "Reroute.008"
        #node Reroute.009
        reroute_009_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_009_2.name = "Reroute.009"
        #node Reroute.010
        reroute_010_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_010_2.name = "Reroute.010"
        #node Reroute.011
        reroute_011_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_011_2.name = "Reroute.011"
        #node Reroute.004
        reroute_004_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_004_3.name = "Reroute.004"
        #node Reroute.005
        reroute_005_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_005_2.name = "Reroute.005"
        #node Reroute.006
        reroute_006_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_006_2.name = "Reroute.006"
        #node Reroute.007
        reroute_007_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_007_2.name = "Reroute.007"
        #node Reroute.003
        reroute_003_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_003_3.name = "Reroute.003"
        #node Group
        group = TerrainShading.nodes.new("ShaderNodeGroup")
        group.label = "dot product float4"
        group.name = "Group"
        group.node_tree = nodegroup

        #node Reroute.127
        reroute_127 = TerrainShading.nodes.new("NodeReroute")
        reroute_127.name = "Reroute.127"
        #node Reroute.133
        reroute_133 = TerrainShading.nodes.new("NodeReroute")
        reroute_133.name = "Reroute.133"
        #node Reroute.077
        reroute_077_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_077_3.name = "Reroute.077"
        #node Reroute.076
        reroute_076_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_076_2.name = "Reroute.076"
        #node Reroute.086
        reroute_086 = TerrainShading.nodes.new("NodeReroute")
        reroute_086.name = "Reroute.086"
        #node Reroute.085
        reroute_085 = TerrainShading.nodes.new("NodeReroute")
        reroute_085.name = "Reroute.085"
        #node Reroute.084
        reroute_084_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_084_2.name = "Reroute.084"
        #node Reroute.083
        reroute_083_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_083_2.name = "Reroute.083"
        #node Reroute.090
        reroute_090_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_090_2.name = "Reroute.090"
        #node Reroute.089
        reroute_089_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_089_2.name = "Reroute.089"
        #node Reroute.091
        reroute_091_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_091_2.name = "Reroute.091"
        #node Group.001
        group_001 = TerrainShading.nodes.new("ShaderNodeGroup")
        group_001.name = "Group.001"
        group_001.node_tree = nodegroup_002

        #node Reroute.082
        reroute_082_1 = TerrainShading.nodes.new("NodeReroute")
        reroute_082_1.name = "Reroute.082"
        #node Reroute.081
        reroute_081_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_081_2.name = "Reroute.081"
        #node Reroute.080
        reroute_080_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_080_2.name = "Reroute.080"
        #node Reroute.079
        reroute_079_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_079_2.name = "Reroute.079"
        #node Reroute.126
        reroute_126 = TerrainShading.nodes.new("NodeReroute")
        reroute_126.name = "Reroute.126"
        #node Reroute.093
        reroute_093_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_093_2.name = "Reroute.093"
        #node Reroute.092
        reroute_092_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_092_2.name = "Reroute.092"
        #node Reroute.088
        reroute_088_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_088_2.name = "Reroute.088"
        #node Reroute.087
        reroute_087_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_087_2.name = "Reroute.087"
        #node Reroute.134
        reroute_134 = TerrainShading.nodes.new("NodeReroute")
        reroute_134.name = "Reroute.134"
        #node Reroute.012
        reroute_012_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_012_2.name = "Reroute.012"
        #node Reroute.013
        reroute_013_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_013_2.name = "Reroute.013"
        #node Reroute.014
        reroute_014_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_014_2.name = "Reroute.014"
        #node Reroute.015
        reroute_015_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_015_2.name = "Reroute.015"
        #node Reroute.019
        reroute_019_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_019_2.name = "Reroute.019"
        #node Reroute.017
        reroute_017_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_017_2.name = "Reroute.017"
        #node Reroute.018
        reroute_018_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_018_2.name = "Reroute.018"
        #node Reroute.016
        reroute_016_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_016_2.name = "Reroute.016"
        #node Reroute.023
        reroute_023_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_023_2.name = "Reroute.023"
        #node Reroute.022
        reroute_022_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_022_2.name = "Reroute.022"
        #node Reroute.021
        reroute_021_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_021_2.name = "Reroute.021"
        #node Reroute.020
        reroute_020_2 = TerrainShading.nodes.new("NodeReroute")
        reroute_020_2.name = "Reroute.020"
        #node Reroute.032
        reroute_032_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_032_3.name = "Reroute.032"
        #node Reroute.034
        reroute_034_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_034_3.name = "Reroute.034"
        #node Reroute.033
        reroute_033_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_033_3.name = "Reroute.033"
        #node Reroute.035
        reroute_035_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_035_3.name = "Reroute.035"
        #node Reroute.036
        reroute_036_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_036_3.name = "Reroute.036"
        #node Reroute.031
        reroute_031_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_031_3.name = "Reroute.031"
        #node Reroute.030
        reroute_030_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_030_3.name = "Reroute.030"
        #node Reroute.029
        reroute_029_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_029_3.name = "Reroute.029"
        #node Reroute.028
        reroute_028_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_028_3.name = "Reroute.028"
        #node Reroute.038
        reroute_038_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_038_3.name = "Reroute.038"
        #node Reroute.039
        reroute_039_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_039_3.name = "Reroute.039"
        #node Reroute.037
        reroute_037_3 = TerrainShading.nodes.new("NodeReroute")
        reroute_037_3.name = "Reroute.037"
        #node Group Output
        group_output_5 = TerrainShading.nodes.new("NodeGroupOutput")
        group_output_5.name = "Group Output"
        group_output_5.is_active_output = True
        #TerrainShading outputs
        #output Color
        compat.new_group_socket(TerrainShading, 'OUTPUT', 'NodeSocketColor', "Diffuse", default_value=(0.0, 0.0, 0.0, 0.0), attribute_domain='POINT')

        #output RGB bump
        compat.new_group_socket(TerrainShading, 'OUTPUT', 'NodeSocketColor', "'RGB' bump", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #output A bump 
        compat.new_group_socket(TerrainShading, 'OUTPUT', 'NodeSocketFloat', "'A' bump ", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output RGB bump#
        compat.new_group_socket(TerrainShading, 'OUTPUT', 'NodeSocketColor', "'RGB' bump#", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT')

        #output A bump#
        compat.new_group_socket(TerrainShading, 'OUTPUT', 'NodeSocketFloat', "'A' bump#", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group.004
        group_004 = TerrainShading.nodes.new("ShaderNodeGroup")
        group_004.name = "Group.004"
        group_004.node_tree = nodegroup_009

        #node Group.003
        group_003 = TerrainShading.nodes.new("ShaderNodeGroup")
        group_003.name = "Group.003"
        group_003.node_tree = nodegroup_008

        #node Group.002
        group_002 = TerrainShading.nodes.new("ShaderNodeGroup")
        group_002.label = "Base detail"
        group_002.name = "Group.002"
        group_002.node_tree = nodegroup_003

        #node Group Input
        group_input_5 = TerrainShading.nodes.new("NodeGroupInput")
        group_input_5.name = "Group Input"
        #TerrainShading inputs
        #input Detail on R
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail on 'R'", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail bump on R
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail 'RGB' bump on 'R'", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail A bump on R
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "Detail 'A' bump on 'R'", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Detail bump# on R
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail 'RGB' bump# on 'R'", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail A bump# on R
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "Detail 'A' bump# on 'R'", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Detail on G
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail on 'G'", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail bump on G
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail 'RGB' bump on 'G'", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail A bump on G
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "Detail 'A' bump on 'G'", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Detail bump# on G
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail 'RGB' bump# on 'G'", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail A bump# on G
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "Detail 'A' bump# on 'G'", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Detail on B
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail on 'B'", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail bump on B
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail 'RGB' bump on 'B'", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail A bump on B
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "Detail 'A' bump on 'B'", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Detail bump# on B
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail 'RGB' bump# on 'B'", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail A bump# on B
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "Detail 'A' bump# on 'B'", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Detail on A
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail on 'A'", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail bump on A
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail 'RGB' bump on 'A'", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail A bump on A
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "Detail 'A' bump on 'A'", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Detail bump# on A
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "Detail 'RGB' bump# on 'A'", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input Detail A bump# on A
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "Detail 'A' bump# on 'A'", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input RGB mask
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "'RGB' Terrain mask", default_value=(0.0, 0.0, 0.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input A mask
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "'A' Terrain mask", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT', hide_value=True)

        #input Terrain color RGB
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketColor', "'RGB' Terrain color", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input Terrain color A
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloat', "'A' Terrain color", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)

        #input Terrain color multiply factor
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketFloatFactor', "Terrain color multiply factor", default_value=2.0, min_value=0.0, max_value=10.0, attribute_domain='POINT')

        #input Enable Hemi AO
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketInt', "Enable baked terrain AO (Enable on EEVEE)", default_value=0, min_value=0, max_value=1, attribute_domain='POINT')

        #input Gamma Correction
        compat.new_group_socket(TerrainShading, 'INPUT', 'NodeSocketInt', "Gamma Correction (don't touch)", default_value=1, min_value=0, max_value=1, attribute_domain='POINT')




        #Set locations
        reroute_130.location = (-3100.0, -260.0)
        reroute_131.location = (-3100.0, -240.0)
        reroute_129.location = (-3100.0, -220.0)
        reroute_128.location = (-3100.0, -200.0)
        reroute_132.location = (-3100.0, -180.0)
        reroute_002_3.location = (-1620.0, 700.0)
        reroute_001_4.location = (-1620.0, 740.0)
        reroute_4.location = (-1620.0, 780.0)
        reroute_008_2.location = (-1620.0, 820.0)
        reroute_009_2.location = (-1620.0, 860.0)
        reroute_010_2.location = (-1620.0, 900.0)
        reroute_011_2.location = (-1620.0, 940.0)
        reroute_004_3.location = (-1620.0, 1000.0)
        reroute_005_2.location = (-1620.0, 1040.0)
        reroute_006_2.location = (-1620.0, 1080.0)
        reroute_007_2.location = (-1620.0, 1120.0)
        reroute_003_3.location = (-1620.0, 660.0)
        group.location = (-3100.0, -280.0)
        reroute_127.location = (-3100.0, -620.0)
        reroute_133.location = (-3100.0, -640.0)
        reroute_077_3.location = (-2960.0, -640.0)
        reroute_076_2.location = (-2960.0, -620.0)
        reroute_086.location = (-2300.0, -320.0)
        reroute_085.location = (-2300.0, -340.0)
        reroute_084_2.location = (-2300.0, -360.0)
        reroute_083_2.location = (-2300.0, -380.0)
        reroute_090_2.location = (-2300.0, -540.0)
        reroute_089_2.location = (-2300.0, -520.0)
        reroute_091_2.location = (-2300.0, -500.0)
        group_001.location = (-3100.0, -480.0)
        reroute_082_1.location = (-2960.0, -200.0)
        reroute_081_2.location = (-2960.0, -220.0)
        reroute_080_2.location = (-2960.0, -240.0)
        reroute_079_2.location = (-2960.0, -260.0)
        reroute_126.location = (-2960.0, -180.0)
        reroute_093_2.location = (-2300.0, -260.0)
        reroute_092_2.location = (-2300.0, -240.0)
        reroute_088_2.location = (-2300.0, -220.0)
        reroute_087_2.location = (-2300.0, -200.0)
        reroute_134.location = (-2300.0, -180.0)
        reroute_012_2.location = (-1620.0, 60.0)
        reroute_013_2.location = (-1620.0, 100.0)
        reroute_014_2.location = (-1620.0, 140.0)
        reroute_015_2.location = (-1620.0, 180.0)
        reroute_019_2.location = (-1620.0, 240.0)
        reroute_017_2.location = (-1620.0, 280.0)
        reroute_018_2.location = (-1620.0, 320.0)
        reroute_016_2.location = (-1620.0, 360.0)
        reroute_023_2.location = (-1620.0, 420.0)
        reroute_022_2.location = (-1620.0, 460.0)
        reroute_021_2.location = (-1620.0, 500.0)
        reroute_020_2.location = (-1620.0, 540.0)
        reroute_032_3.location = (-1620.0, -220.0)
        reroute_034_3.location = (-1620.0, -140.0)
        reroute_033_3.location = (-1620.0, -180.0)
        reroute_035_3.location = (-1620.0, -100.0)
        reroute_036_3.location = (-1620.0, -60.0)
        reroute_031_3.location = (-1620.0, -280.0)
        reroute_030_3.location = (-1620.0, -320.0)
        reroute_029_3.location = (-1620.0, -360.0)
        reroute_028_3.location = (-1620.0, -400.0)
        reroute_038_3.location = (-1620.0, -520.0)
        reroute_039_3.location = (-1620.0, -560.0)
        reroute_037_3.location = (-1620.0, -480.0)
        group_output_5.location = (-560.0, 200.0)
        group_004.location = (-1380.0, 1120.0)
        group_003.location = (-1380.0, 540.0)
        group_002.location = (-1380.0, -100.0)
        group_input_5.location = (-3969.734130859375, 120.0)

        #Set dimensions
        reroute_130.width, reroute_130.height = 16.0, 100.0
        reroute_131.width, reroute_131.height = 16.0, 100.0
        reroute_129.width, reroute_129.height = 16.0, 100.0
        reroute_128.width, reroute_128.height = 16.0, 100.0
        reroute_132.width, reroute_132.height = 16.0, 100.0
        reroute_002_3.width, reroute_002_3.height = 16.0, 100.0
        reroute_001_4.width, reroute_001_4.height = 16.0, 100.0
        reroute_4.width, reroute_4.height = 16.0, 100.0
        reroute_008_2.width, reroute_008_2.height = 16.0, 100.0
        reroute_009_2.width, reroute_009_2.height = 16.0, 100.0
        reroute_010_2.width, reroute_010_2.height = 16.0, 100.0
        reroute_011_2.width, reroute_011_2.height = 16.0, 100.0
        reroute_004_3.width, reroute_004_3.height = 16.0, 100.0
        reroute_005_2.width, reroute_005_2.height = 16.0, 100.0
        reroute_006_2.width, reroute_006_2.height = 16.0, 100.0
        reroute_007_2.width, reroute_007_2.height = 16.0, 100.0
        reroute_003_3.width, reroute_003_3.height = 16.0, 100.0
        group.width, group.height = 140.0, 100.0
        reroute_127.width, reroute_127.height = 16.0, 100.0
        reroute_133.width, reroute_133.height = 16.0, 100.0
        reroute_077_3.width, reroute_077_3.height = 16.0, 100.0
        reroute_076_2.width, reroute_076_2.height = 16.0, 100.0
        reroute_086.width, reroute_086.height = 16.0, 100.0
        reroute_085.width, reroute_085.height = 16.0, 100.0
        reroute_084_2.width, reroute_084_2.height = 16.0, 100.0
        reroute_083_2.width, reroute_083_2.height = 16.0, 100.0
        reroute_090_2.width, reroute_090_2.height = 16.0, 100.0
        reroute_089_2.width, reroute_089_2.height = 16.0, 100.0
        reroute_091_2.width, reroute_091_2.height = 16.0, 100.0
        group_001.width, group_001.height = 140.0, 100.0
        reroute_082_1.width, reroute_082_1.height = 16.0, 100.0
        reroute_081_2.width, reroute_081_2.height = 16.0, 100.0
        reroute_080_2.width, reroute_080_2.height = 16.0, 100.0
        reroute_079_2.width, reroute_079_2.height = 16.0, 100.0
        reroute_126.width, reroute_126.height = 16.0, 100.0
        reroute_093_2.width, reroute_093_2.height = 16.0, 100.0
        reroute_092_2.width, reroute_092_2.height = 16.0, 100.0
        reroute_088_2.width, reroute_088_2.height = 16.0, 100.0
        reroute_087_2.width, reroute_087_2.height = 16.0, 100.0
        reroute_134.width, reroute_134.height = 16.0, 100.0
        reroute_012_2.width, reroute_012_2.height = 16.0, 100.0
        reroute_013_2.width, reroute_013_2.height = 16.0, 100.0
        reroute_014_2.width, reroute_014_2.height = 16.0, 100.0
        reroute_015_2.width, reroute_015_2.height = 16.0, 100.0
        reroute_019_2.width, reroute_019_2.height = 16.0, 100.0
        reroute_017_2.width, reroute_017_2.height = 16.0, 100.0
        reroute_018_2.width, reroute_018_2.height = 16.0, 100.0
        reroute_016_2.width, reroute_016_2.height = 16.0, 100.0
        reroute_023_2.width, reroute_023_2.height = 16.0, 100.0
        reroute_022_2.width, reroute_022_2.height = 16.0, 100.0
        reroute_021_2.width, reroute_021_2.height = 16.0, 100.0
        reroute_020_2.width, reroute_020_2.height = 16.0, 100.0
        reroute_032_3.width, reroute_032_3.height = 16.0, 100.0
        reroute_034_3.width, reroute_034_3.height = 16.0, 100.0
        reroute_033_3.width, reroute_033_3.height = 16.0, 100.0
        reroute_035_3.width, reroute_035_3.height = 16.0, 100.0
        reroute_036_3.width, reroute_036_3.height = 16.0, 100.0
        reroute_031_3.width, reroute_031_3.height = 16.0, 100.0
        reroute_030_3.width, reroute_030_3.height = 16.0, 100.0
        reroute_029_3.width, reroute_029_3.height = 16.0, 100.0
        reroute_028_3.width, reroute_028_3.height = 16.0, 100.0
        reroute_038_3.width, reroute_038_3.height = 16.0, 100.0
        reroute_039_3.width, reroute_039_3.height = 16.0, 100.0
        reroute_037_3.width, reroute_037_3.height = 16.0, 100.0
        group_output_5.width, group_output_5.height = 264.7813720703125, 100.0
        group_004.width, group_004.height = 140.0, 100.0
        group_003.width, group_003.height = 140.0, 100.0
        group_002.width, group_002.height = 140.0, 100.0
        group_input_5.width, group_input_5.height = 169.734130859375, 100.0

        #initialize TerrainShading links
        #group_input_5.A mask -> group.A mask
        TerrainShading.links.new(group_input_5.outputs[21], group.inputs[1])
        #group_input_5.RGB mask -> group.RGB mask
        TerrainShading.links.new(group_input_5.outputs[20], group.inputs[0])
        #reroute_127.Output -> reroute_076_2.Input
        TerrainShading.links.new(reroute_127.outputs[0], reroute_076_2.inputs[0])
        #reroute_130.Output -> reroute_079_2.Input
        TerrainShading.links.new(reroute_130.outputs[0], reroute_079_2.inputs[0])
        #reroute_131.Output -> reroute_080_2.Input
        TerrainShading.links.new(reroute_131.outputs[0], reroute_080_2.inputs[0])
        #reroute_129.Output -> reroute_081_2.Input
        TerrainShading.links.new(reroute_129.outputs[0], reroute_081_2.inputs[0])
        #reroute_128.Output -> reroute_082_1.Input
        TerrainShading.links.new(reroute_128.outputs[0], reroute_082_1.inputs[0])
        #group.A -> reroute_083_2.Input
        TerrainShading.links.new(group.outputs[3], reroute_083_2.inputs[0])
        #group.B -> reroute_084_2.Input
        TerrainShading.links.new(group.outputs[2], reroute_084_2.inputs[0])
        #group.G -> reroute_085.Input
        TerrainShading.links.new(group.outputs[1], reroute_085.inputs[0])
        #group.R -> reroute_086.Input
        TerrainShading.links.new(group.outputs[0], reroute_086.inputs[0])
        #reroute_132.Output -> reroute_126.Input
        TerrainShading.links.new(reroute_132.outputs[0], reroute_126.inputs[0])
        #group_002.Result -> group_output_5.Color
        TerrainShading.links.new(group_002.outputs[0], group_output_5.inputs[0])
        #group_input_5.Terrain color multiply factor -> group_001.Mul
        TerrainShading.links.new(group_input_5.outputs[24], group_001.inputs[0])
        #group_input_5.Terrain color RGB -> group_001.Mask
        TerrainShading.links.new(group_input_5.outputs[22], group_001.inputs[1])
        #group_input_5.Detail on A -> reroute_130.Input
        TerrainShading.links.new(group_input_5.outputs[15], reroute_130.inputs[0])
        #group_input_5.Detail on B -> reroute_131.Input
        TerrainShading.links.new(group_input_5.outputs[10], reroute_131.inputs[0])
        #group_input_5.Detail on G -> reroute_129.Input
        TerrainShading.links.new(group_input_5.outputs[5], reroute_129.inputs[0])
        #group_input_5.Detail on R -> reroute_128.Input
        TerrainShading.links.new(group_input_5.outputs[0], reroute_128.inputs[0])
        #group_input_5.Enable Hemi AO -> reroute_132.Input
        TerrainShading.links.new(group_input_5.outputs[25], reroute_132.inputs[0])
        #reroute_086.Output -> reroute_4.Input
        TerrainShading.links.new(reroute_086.outputs[0], reroute_4.inputs[0])
        #reroute_085.Output -> reroute_001_4.Input
        TerrainShading.links.new(reroute_085.outputs[0], reroute_001_4.inputs[0])
        #reroute_084_2.Output -> reroute_002_3.Input
        TerrainShading.links.new(reroute_084_2.outputs[0], reroute_002_3.inputs[0])
        #reroute_083_2.Output -> reroute_003_3.Input
        TerrainShading.links.new(reroute_083_2.outputs[0], reroute_003_3.inputs[0])
        #group_input_5.Detail bump# on R -> reroute_007_2.Input
        TerrainShading.links.new(group_input_5.outputs[3], reroute_007_2.inputs[0])
        #group_input_5.Detail bump# on G -> reroute_006_2.Input
        TerrainShading.links.new(group_input_5.outputs[8], reroute_006_2.inputs[0])
        #group_input_5.Detail bump# on B -> reroute_005_2.Input
        TerrainShading.links.new(group_input_5.outputs[13], reroute_005_2.inputs[0])
        #group_input_5.Detail bump# on A -> reroute_004_3.Input
        TerrainShading.links.new(group_input_5.outputs[18], reroute_004_3.inputs[0])
        #group_input_5.Detail A bump# on R -> reroute_011_2.Input
        TerrainShading.links.new(group_input_5.outputs[4], reroute_011_2.inputs[0])
        #group_input_5.Detail A bump# on G -> reroute_010_2.Input
        TerrainShading.links.new(group_input_5.outputs[9], reroute_010_2.inputs[0])
        #group_input_5.Detail A bump# on B -> reroute_009_2.Input
        TerrainShading.links.new(group_input_5.outputs[14], reroute_009_2.inputs[0])
        #group_input_5.Detail A bump# on A -> reroute_008_2.Input
        TerrainShading.links.new(group_input_5.outputs[19], reroute_008_2.inputs[0])
        #reroute_086.Output -> reroute_015_2.Input
        TerrainShading.links.new(reroute_086.outputs[0], reroute_015_2.inputs[0])
        #reroute_085.Output -> reroute_014_2.Input
        TerrainShading.links.new(reroute_085.outputs[0], reroute_014_2.inputs[0])
        #reroute_084_2.Output -> reroute_013_2.Input
        TerrainShading.links.new(reroute_084_2.outputs[0], reroute_013_2.inputs[0])
        #reroute_083_2.Output -> reroute_012_2.Input
        TerrainShading.links.new(reroute_083_2.outputs[0], reroute_012_2.inputs[0])
        #group_input_5.Detail bump on R -> reroute_020_2.Input
        TerrainShading.links.new(group_input_5.outputs[1], reroute_020_2.inputs[0])
        #group_input_5.Detail A bump on R -> reroute_016_2.Input
        TerrainShading.links.new(group_input_5.outputs[2], reroute_016_2.inputs[0])
        #group_input_5.Detail bump on G -> reroute_021_2.Input
        TerrainShading.links.new(group_input_5.outputs[6], reroute_021_2.inputs[0])
        #group_input_5.Detail A bump on G -> reroute_018_2.Input
        TerrainShading.links.new(group_input_5.outputs[7], reroute_018_2.inputs[0])
        #group_input_5.Detail bump on B -> reroute_022_2.Input
        TerrainShading.links.new(group_input_5.outputs[11], reroute_022_2.inputs[0])
        #group_input_5.Detail A bump on B -> reroute_017_2.Input
        TerrainShading.links.new(group_input_5.outputs[12], reroute_017_2.inputs[0])
        #group_input_5.Detail bump on A -> reroute_023_2.Input
        TerrainShading.links.new(group_input_5.outputs[16], reroute_023_2.inputs[0])
        #group_input_5.Detail A bump on A -> reroute_019_2.Input
        TerrainShading.links.new(group_input_5.outputs[17], reroute_019_2.inputs[0])
        #reroute_012_2.Output -> group_003.Mask A
        TerrainShading.links.new(reroute_012_2.outputs[0], group_003.inputs[11])
        #reroute_013_2.Output -> group_003.Mask B
        TerrainShading.links.new(reroute_013_2.outputs[0], group_003.inputs[10])
        #reroute_014_2.Output -> group_003.Mask G
        TerrainShading.links.new(reroute_014_2.outputs[0], group_003.inputs[9])
        #reroute_015_2.Output -> group_003.Mask R
        TerrainShading.links.new(reroute_015_2.outputs[0], group_003.inputs[8])
        #reroute_019_2.Output -> group_003.A Detail A
        TerrainShading.links.new(reroute_019_2.outputs[0], group_003.inputs[7])
        #reroute_017_2.Output -> group_003.A Detail B
        TerrainShading.links.new(reroute_017_2.outputs[0], group_003.inputs[6])
        #reroute_018_2.Output -> group_003.A Detail G
        TerrainShading.links.new(reroute_018_2.outputs[0], group_003.inputs[5])
        #reroute_016_2.Output -> group_003.A Detail R
        TerrainShading.links.new(reroute_016_2.outputs[0], group_003.inputs[4])
        #reroute_023_2.Output -> group_003.RGB Detail A
        TerrainShading.links.new(reroute_023_2.outputs[0], group_003.inputs[3])
        #reroute_022_2.Output -> group_003.RGB Detail B
        TerrainShading.links.new(reroute_022_2.outputs[0], group_003.inputs[2])
        #reroute_021_2.Output -> group_003.RGB Detail G
        TerrainShading.links.new(reroute_021_2.outputs[0], group_003.inputs[1])
        #reroute_020_2.Output -> group_003.RGB Detail R
        TerrainShading.links.new(reroute_020_2.outputs[0], group_003.inputs[0])
        #group_003.A bump -> group_output_5.A bump 
        TerrainShading.links.new(group_003.outputs[1], group_output_5.inputs[2])
        #group_003.RGB bump -> group_output_5.RGB bump
        TerrainShading.links.new(group_003.outputs[0], group_output_5.inputs[1])
        #reroute_003_3.Output -> group_004.Mask on A
        TerrainShading.links.new(reroute_003_3.outputs[0], group_004.inputs[11])
        #reroute_002_3.Output -> group_004.Mask on B
        TerrainShading.links.new(reroute_002_3.outputs[0], group_004.inputs[10])
        #reroute_001_4.Output -> group_004.Mask on G
        TerrainShading.links.new(reroute_001_4.outputs[0], group_004.inputs[9])
        #reroute_4.Output -> group_004.Mask on R
        TerrainShading.links.new(reroute_4.outputs[0], group_004.inputs[8])
        #reroute_008_2.Output -> group_004.A Detail A
        TerrainShading.links.new(reroute_008_2.outputs[0], group_004.inputs[7])
        #reroute_009_2.Output -> group_004.A Detail B
        TerrainShading.links.new(reroute_009_2.outputs[0], group_004.inputs[6])
        #reroute_010_2.Output -> group_004.A Detail G
        TerrainShading.links.new(reroute_010_2.outputs[0], group_004.inputs[5])
        #reroute_011_2.Output -> group_004.A Detail R
        TerrainShading.links.new(reroute_011_2.outputs[0], group_004.inputs[4])
        #reroute_004_3.Output -> group_004.RGB Detail A
        TerrainShading.links.new(reroute_004_3.outputs[0], group_004.inputs[3])
        #reroute_005_2.Output -> group_004.RGB Detail B
        TerrainShading.links.new(reroute_005_2.outputs[0], group_004.inputs[2])
        #reroute_006_2.Output -> group_004.RGB Detail G
        TerrainShading.links.new(reroute_006_2.outputs[0], group_004.inputs[1])
        #reroute_007_2.Output -> group_004.RGB Detail R
        TerrainShading.links.new(reroute_007_2.outputs[0], group_004.inputs[0])
        #group_004.Output -> group_output_5.RGB bump#
        TerrainShading.links.new(group_004.outputs[1], group_output_5.inputs[3])
        #group_004.Output -> group_output_5.A bump#
        TerrainShading.links.new(group_004.outputs[0], group_output_5.inputs[4])
        #reroute_133.Output -> reroute_077_3.Input
        TerrainShading.links.new(reroute_133.outputs[0], reroute_077_3.inputs[0])
        #reroute_087_2.Output -> reroute_035_3.Input
        TerrainShading.links.new(reroute_087_2.outputs[0], reroute_035_3.inputs[0])
        #reroute_088_2.Output -> reroute_034_3.Input
        TerrainShading.links.new(reroute_088_2.outputs[0], reroute_034_3.inputs[0])
        #reroute_092_2.Output -> reroute_033_3.Input
        TerrainShading.links.new(reroute_092_2.outputs[0], reroute_033_3.inputs[0])
        #reroute_093_2.Output -> reroute_032_3.Input
        TerrainShading.links.new(reroute_093_2.outputs[0], reroute_032_3.inputs[0])
        #reroute_086.Output -> reroute_031_3.Input
        TerrainShading.links.new(reroute_086.outputs[0], reroute_031_3.inputs[0])
        #reroute_085.Output -> reroute_030_3.Input
        TerrainShading.links.new(reroute_085.outputs[0], reroute_030_3.inputs[0])
        #reroute_084_2.Output -> reroute_029_3.Input
        TerrainShading.links.new(reroute_084_2.outputs[0], reroute_029_3.inputs[0])
        #reroute_083_2.Output -> reroute_028_3.Input
        TerrainShading.links.new(reroute_083_2.outputs[0], reroute_028_3.inputs[0])
        #reroute_035_3.Output -> group_002.Color
        TerrainShading.links.new(reroute_035_3.outputs[0], group_002.inputs[1])
        #reroute_034_3.Output -> group_002.Color
        TerrainShading.links.new(reroute_034_3.outputs[0], group_002.inputs[2])
        #reroute_033_3.Output -> group_002.Color
        TerrainShading.links.new(reroute_033_3.outputs[0], group_002.inputs[3])
        #reroute_032_3.Output -> group_002.Color
        TerrainShading.links.new(reroute_032_3.outputs[0], group_002.inputs[4])
        #reroute_134.Output -> reroute_036_3.Input
        TerrainShading.links.new(reroute_134.outputs[0], reroute_036_3.inputs[0])
        #reroute_036_3.Output -> group_002.Enable Hemi AO
        TerrainShading.links.new(reroute_036_3.outputs[0], group_002.inputs[0])
        #reroute_031_3.Output -> group_002.Input
        TerrainShading.links.new(reroute_031_3.outputs[0], group_002.inputs[5])
        #reroute_030_3.Output -> group_002.Input
        TerrainShading.links.new(reroute_030_3.outputs[0], group_002.inputs[6])
        #reroute_029_3.Output -> group_002.Input
        TerrainShading.links.new(reroute_029_3.outputs[0], group_002.inputs[7])
        #reroute_028_3.Output -> group_002.Input
        TerrainShading.links.new(reroute_028_3.outputs[0], group_002.inputs[8])
        #reroute_077_3.Output -> reroute_090_2.Input
        TerrainShading.links.new(reroute_077_3.outputs[0], reroute_090_2.inputs[0])
        #reroute_076_2.Output -> reroute_089_2.Input
        TerrainShading.links.new(reroute_076_2.outputs[0], reroute_089_2.inputs[0])
        #reroute_090_2.Output -> reroute_039_3.Input
        TerrainShading.links.new(reroute_090_2.outputs[0], reroute_039_3.inputs[0])
        #reroute_089_2.Output -> reroute_038_3.Input
        TerrainShading.links.new(reroute_089_2.outputs[0], reroute_038_3.inputs[0])
        #reroute_038_3.Output -> group_002.Gamma correction
        TerrainShading.links.new(reroute_038_3.outputs[0], group_002.inputs[10])
        #reroute_039_3.Output -> group_002.Terrain mask A
        TerrainShading.links.new(reroute_039_3.outputs[0], group_002.inputs[11])
        #group_001.Color -> reroute_091_2.Input
        TerrainShading.links.new(group_001.outputs[0], reroute_091_2.inputs[0])
        #reroute_091_2.Output -> reroute_037_3.Input
        TerrainShading.links.new(reroute_091_2.outputs[0], reroute_037_3.inputs[0])
        #reroute_037_3.Output -> group_002.Terrain mask RGB
        TerrainShading.links.new(reroute_037_3.outputs[0], group_002.inputs[9])
        #reroute_079_2.Output -> reroute_093_2.Input
        TerrainShading.links.new(reroute_079_2.outputs[0], reroute_093_2.inputs[0])
        #reroute_080_2.Output -> reroute_092_2.Input
        TerrainShading.links.new(reroute_080_2.outputs[0], reroute_092_2.inputs[0])
        #reroute_081_2.Output -> reroute_088_2.Input
        TerrainShading.links.new(reroute_081_2.outputs[0], reroute_088_2.inputs[0])
        #reroute_082_1.Output -> reroute_087_2.Input
        TerrainShading.links.new(reroute_082_1.outputs[0], reroute_087_2.inputs[0])
        #reroute_126.Output -> reroute_134.Input
        TerrainShading.links.new(reroute_126.outputs[0], reroute_134.inputs[0])
        #group_input_5.Terrain color A -> reroute_133.Input
        TerrainShading.links.new(group_input_5.outputs[23], reroute_133.inputs[0])
        #group_input_5.Gamma Correction -> reroute_127.Input
        TerrainShading.links.new(group_input_5.outputs[26], reroute_127.inputs[0])
        return TerrainShading

    TerrainShading = TerrainShading_node_group()
    compat.cleanup_disabled_links(TerrainShading)
    return TerrainShading
