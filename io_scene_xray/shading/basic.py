# Auto-adapted from S.T.A.L.K.E.R. Shading v3.7 (by theysani)
# Updated for Blender 4.0 / 5.x compatibility and node-group reuse.

# blender modules
import bpy

# addon modules
from . import compat


GROUP_NAME = 'Basic Shading'


def get_basic_shading_group():
    existing = bpy.data.node_groups.get(GROUP_NAME)
    if existing is not None:
        return existing


    #initialize RestoreNMapAndGlossFromED_DUMMY_DUMPTextures node group
    def restorenmapandglossfromed_dummy_dumptextures_node_group():

        existing = bpy.data.node_groups.get("RestoreNMapAndGlossFromED_DUMMY_DUMPTextures")
        if existing is not None:
            return existing
        restorenmapandglossfromed_dummy_dumptextures = bpy.data.node_groups.new(type='ShaderNodeTree', name="RestoreNMapAndGlossFromED_DUMMY_DUMPTextures")

        #initialize restorenmapandglossfromed_dummy_dumptextures nodes
        #node Reroute.002
        reroute_002 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("NodeReroute")
        reroute_002.name = "Reroute.002"
        #node Separate Color.003
        separate_color_003 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeSeparateColor")
        separate_color_003.name = "Separate Color.003"
        separate_color_003.mode = 'RGB'

        #node Group Input
        group_input = restorenmapandglossfromed_dummy_dumptextures.nodes.new("NodeGroupInput")
        group_input.name = "Group Input"
        #restorenmapandglossfromed_dummy_dumptextures inputs
        #input _bump texture
        compat.new_group_socket(restorenmapandglossfromed_dummy_dumptextures, 'INPUT', 'NodeSocketColor', "_bump texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input alpha from _bump
        compat.new_group_socket(restorenmapandglossfromed_dummy_dumptextures, 'INPUT', 'NodeSocketFloatFactor', "alpha from _bump", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)

        #input _bump# texture
        compat.new_group_socket(restorenmapandglossfromed_dummy_dumptextures, 'INPUT', 'NodeSocketColor', "_bump# texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)



        #node Math.014
        math_014 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_014.name = "Math.014"
        math_014.operation = 'SUBTRACT'
        math_014.use_clamp = False
        #Value_001
        math_014.inputs[1].default_value = 1.0
        #Value_002
        math_014.inputs[2].default_value = 0.5

        #node Math.018
        math_018 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_018.name = "Math.018"
        math_018.operation = 'SUBTRACT'
        math_018.use_clamp = False
        #Value_001
        math_018.inputs[1].default_value = 1.0
        #Value_002
        math_018.inputs[2].default_value = 0.5

        #node Math.004
        math_004 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_004.name = "Math.004"
        math_004.operation = 'SUBTRACT'
        math_004.use_clamp = False
        #Value_001
        math_004.inputs[1].default_value = 1.0
        #Value_002
        math_004.inputs[2].default_value = 0.5

        #node Math.007
        math_007 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_007.name = "Math.007"
        math_007.operation = 'ADD'
        math_007.use_clamp = False
        #Value_002
        math_007.inputs[2].default_value = 0.5

        #node Math.006
        math_006 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_006.name = "Math.006"
        math_006.operation = 'ADD'
        math_006.use_clamp = False
        #Value_002
        math_006.inputs[2].default_value = 0.5

        #node Math.005
        math_005 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_005.name = "Math.005"
        math_005.operation = 'ADD'
        math_005.use_clamp = False
        #Value_002
        math_005.inputs[2].default_value = 0.5

        #node Separate Color.001
        separate_color_001 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeSeparateColor")
        separate_color_001.name = "Separate Color.001"
        separate_color_001.mode = 'RGB'

        #node Math.016
        math_016 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_016.name = "Math.016"
        math_016.operation = 'ADD'
        math_016.use_clamp = False
        #Value_002
        math_016.inputs[2].default_value = 0.5

        #node Math.017
        math_017 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_017.name = "Math.017"
        math_017.operation = 'ADD'
        math_017.use_clamp = False
        #Value_002
        math_017.inputs[2].default_value = 0.5

        #node Math.022
        math_022 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_022.name = "Math.022"
        math_022.operation = 'SQRT'
        math_022.use_clamp = False
        #Value_001
        math_022.inputs[1].default_value = 0.5
        #Value_002
        math_022.inputs[2].default_value = 0.5

        #node Math.012
        math_012 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_012.name = "Math.012"
        math_012.operation = 'DIVIDE'
        math_012.use_clamp = False
        #Value_002
        math_012.inputs[2].default_value = 0.5

        #node Value
        value = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeValue")
        value.name = "Value"

        value.outputs[0].default_value = 1.0
        #node Math.021
        math_021 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_021.name = "Math.021"
        math_021.operation = 'MULTIPLY'
        math_021.use_clamp = False
        #Value_002
        math_021.inputs[2].default_value = 0.5

        #node Math.020
        math_020 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_020.name = "Math.020"
        math_020.operation = 'MULTIPLY'
        math_020.use_clamp = False
        #Value_002
        math_020.inputs[2].default_value = 0.5

        #node Math.019
        math_019 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_019.name = "Math.019"
        math_019.operation = 'MULTIPLY'
        math_019.use_clamp = False
        #Value_002
        math_019.inputs[2].default_value = 0.5

        #node Math.015
        math_015 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_015.name = "Math.015"
        math_015.operation = 'MULTIPLY'
        math_015.use_clamp = False
        #Value_002
        math_015.inputs[2].default_value = 0.5

        #node Math.023
        math_023 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_023.name = "Math.023"
        math_023.operation = 'MULTIPLY'
        math_023.use_clamp = False
        #Value_002
        math_023.inputs[2].default_value = 0.5

        #node Math.013
        math_013 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_013.name = "Math.013"
        math_013.operation = 'MULTIPLY'
        math_013.use_clamp = False
        #Value_002
        math_013.inputs[2].default_value = 0.5

        #node Math.008
        math_008 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_008.name = "Math.008"
        math_008.operation = 'MULTIPLY'
        math_008.use_clamp = False
        #Value_001
        math_008.inputs[1].default_value = 0.5
        #Value_002
        math_008.inputs[2].default_value = 0.5

        #node Math.002
        math_002 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_002.name = "Math.002"
        math_002.operation = 'MULTIPLY'
        math_002.use_clamp = False
        #Value_001
        math_002.inputs[1].default_value = 0.5
        #Value_002
        math_002.inputs[2].default_value = 0.5

        #node Math.003
        math_003 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_003.name = "Math.003"
        math_003.operation = 'MULTIPLY'
        math_003.use_clamp = False
        #Value_001
        math_003.inputs[1].default_value = 0.5
        #Value_002
        math_003.inputs[2].default_value = 0.5

        #node Math.011
        math_011 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_011.name = "Math.011"
        math_011.operation = 'ADD'
        math_011.use_clamp = False
        #Value_001
        math_011.inputs[1].default_value = 0.5
        #Value_002
        math_011.inputs[2].default_value = 0.5

        #node Clamp.003
        clamp_003 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeClamp")
        clamp_003.name = "Clamp.003"
        clamp_003.clamp_type = 'MINMAX'
        #Min
        clamp_003.inputs[1].default_value = 0.0
        #Max
        clamp_003.inputs[2].default_value = 1.0

        #node Math.010
        math_010 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_010.name = "Math.010"
        math_010.operation = 'ADD'
        math_010.use_clamp = False
        #Value_001
        math_010.inputs[1].default_value = 0.5
        #Value_002
        math_010.inputs[2].default_value = 0.5

        #node Clamp.001
        clamp_001 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeClamp")
        clamp_001.name = "Clamp.001"
        clamp_001.clamp_type = 'MINMAX'
        #Min
        clamp_001.inputs[1].default_value = 0.0
        #Max
        clamp_001.inputs[2].default_value = 1.0

        #node Math.009
        math_009 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeMath")
        math_009.name = "Math.009"
        math_009.operation = 'ADD'
        math_009.use_clamp = False
        #Value_001
        math_009.inputs[1].default_value = 0.5
        #Value_002
        math_009.inputs[2].default_value = 0.5

        #node Combine Color
        combine_color = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeCombineColor")
        combine_color.name = "Combine Color"
        combine_color.mode = 'RGB'

        #node Separate Color.002
        separate_color_002 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeSeparateColor")
        separate_color_002.name = "Separate Color.002"
        separate_color_002.mode = 'RGB'

        #node Clamp.002
        clamp_002 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeClamp")
        clamp_002.name = "Clamp.002"
        clamp_002.clamp_type = 'MINMAX'
        #Min
        clamp_002.inputs[1].default_value = 0.0
        #Max
        clamp_002.inputs[2].default_value = 1.0

        #node Combine Color.001
        combine_color_001 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeCombineColor")
        combine_color_001.name = "Combine Color.001"
        combine_color_001.mode = 'RGB'

        #node Group Output
        group_output = restorenmapandglossfromed_dummy_dumptextures.nodes.new("NodeGroupOutput")
        group_output.name = "Group Output"
        group_output.is_active_output = True
        #restorenmapandglossfromed_dummy_dumptextures outputs
        #output Gloss from _bump R
        compat.new_group_socket(restorenmapandglossfromed_dummy_dumptextures, 'OUTPUT', 'NodeSocketFloat', "Gloss from _bump R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Normal Map Output
        compat.new_group_socket(restorenmapandglossfromed_dummy_dumptextures, 'OUTPUT', 'NodeSocketVector', "Normal Map Output", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Invert.002
        invert_002 = restorenmapandglossfromed_dummy_dumptextures.nodes.new("ShaderNodeInvert")
        invert_002.name = "Invert.002"
        #Fac
        invert_002.inputs[0].default_value = 1.0


        #Set locations
        reroute_002.location = (-2100.0, 520.0)
        separate_color_003.location = (-2440.0, 40.0)
        group_input.location = (-2800.0, -220.0)
        math_014.location = (-1460.0, -360.0)
        math_018.location = (-1460.0, -200.0)
        math_004.location = (-1460.0, -520.0)
        math_007.location = (-900.0, -420.0)
        math_006.location = (-900.0, -260.0)
        math_005.location = (-900.0, -100.0)
        separate_color_001.location = (-1460.0, 80.0)
        math_016.location = (-240.0, 140.0)
        math_017.location = (20.0, 220.0)
        math_022.location = (220.0, 300.0)
        math_012.location = (460.0, 520.0)
        value.location = (40.0, 440.0)
        math_021.location = (1040.0, -340.0)
        math_020.location = (1040.0, -180.0)
        math_019.location = (1040.0, -20.0)
        math_015.location = (-340.0, -300.0)
        math_023.location = (-460.0, -140.0)
        math_013.location = (-620.0, 20.0)
        math_008.location = (1200.0, -340.0)
        math_002.location = (1200.0, -180.0)
        math_003.location = (1200.0, -20.0)
        math_011.location = (1360.0, -20.0)
        clamp_003.location = (1520.0, -20.0)
        math_010.location = (1360.0, -180.0)
        clamp_001.location = (1520.0, -180.0)
        math_009.location = (1360.0, -340.0)
        combine_color.location = (-1700.0, 80.0)
        separate_color_002.location = (-1700.0, -420.0)
        clamp_002.location = (1520.0, -340.0)
        combine_color_001.location = (2220.0, -140.0)
        group_output.location = (2640.0, 580.0)
        invert_002.location = (1760.0, -220.0)

        #Set dimensions
        reroute_002.width, reroute_002.height = 100.0, 100.0
        separate_color_003.width, separate_color_003.height = 140.0, 100.0
        group_input.width, group_input.height = 140.0, 100.0
        math_014.width, math_014.height = 140.0, 100.0
        math_018.width, math_018.height = 140.0, 100.0
        math_004.width, math_004.height = 140.0, 100.0
        math_007.width, math_007.height = 140.0, 100.0
        math_006.width, math_006.height = 140.0, 100.0
        math_005.width, math_005.height = 140.0, 100.0
        separate_color_001.width, separate_color_001.height = 140.0, 100.0
        math_016.width, math_016.height = 140.0, 100.0
        math_017.width, math_017.height = 140.0, 100.0
        math_022.width, math_022.height = 140.0, 100.0
        math_012.width, math_012.height = 140.0, 100.0
        value.width, value.height = 140.0, 100.0
        math_021.width, math_021.height = 140.0, 100.0
        math_020.width, math_020.height = 140.0, 100.0
        math_019.width, math_019.height = 140.0, 100.0
        math_015.width, math_015.height = 140.0, 100.0
        math_023.width, math_023.height = 140.0, 100.0
        math_013.width, math_013.height = 140.0, 100.0
        math_008.width, math_008.height = 140.0, 100.0
        math_002.width, math_002.height = 140.0, 100.0
        math_003.width, math_003.height = 140.0, 100.0
        math_011.width, math_011.height = 140.0, 100.0
        clamp_003.width, clamp_003.height = 140.0, 100.0
        math_010.width, math_010.height = 140.0, 100.0
        clamp_001.width, clamp_001.height = 140.0, 100.0
        math_009.width, math_009.height = 140.0, 100.0
        combine_color.width, combine_color.height = 140.0, 100.0
        separate_color_002.width, separate_color_002.height = 140.0, 100.0
        clamp_002.width, clamp_002.height = 140.0, 100.0
        combine_color_001.width, combine_color_001.height = 140.0, 100.0
        group_output.width, group_output.height = 140.0, 100.0
        invert_002.width, invert_002.height = 140.0, 100.0

        #initialize restorenmapandglossfromed_dummy_dumptextures links
        #clamp_001.Result -> invert_002.Color
        restorenmapandglossfromed_dummy_dumptextures.links.new(clamp_001.outputs[0], invert_002.inputs[1])
        #math_007.Value -> math_015.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_007.outputs[0], math_015.inputs[1])
        #math_012.Value -> math_021.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_012.outputs[0], math_021.inputs[1])
        #separate_color_002.Red -> math_018.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(separate_color_002.outputs[0], math_018.inputs[0])
        #math_009.Value -> clamp_002.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_009.outputs[0], clamp_002.inputs[0])
        #math_015.Value -> math_017.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_015.outputs[0], math_017.inputs[1])
        #math_020.Value -> math_002.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_020.outputs[0], math_002.inputs[0])
        #separate_color_003.Green -> combine_color.Blue
        restorenmapandglossfromed_dummy_dumptextures.links.new(separate_color_003.outputs[1], combine_color.inputs[2])
        #separate_color_001.Blue -> math_007.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(separate_color_001.outputs[2], math_007.inputs[0])
        #math_023.Value -> math_016.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_023.outputs[0], math_016.inputs[1])
        #math_013.Value -> math_016.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_013.outputs[0], math_016.inputs[0])
        #value.Value -> math_012.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(value.outputs[0], math_012.inputs[0])
        #separate_color_001.Green -> math_006.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(separate_color_001.outputs[1], math_006.inputs[0])
        #math_011.Value -> clamp_003.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_011.outputs[0], clamp_003.inputs[0])
        #math_003.Value -> math_011.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_003.outputs[0], math_011.inputs[0])
        #clamp_003.Result -> combine_color_001.Red
        restorenmapandglossfromed_dummy_dumptextures.links.new(clamp_003.outputs[0], combine_color_001.inputs[0])
        #separate_color_002.Blue -> math_004.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(separate_color_002.outputs[2], math_004.inputs[0])
        #math_017.Value -> math_022.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_017.outputs[0], math_022.inputs[0])
        #math_006.Value -> math_020.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_006.outputs[0], math_020.inputs[0])
        #math_002.Value -> math_010.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_002.outputs[0], math_010.inputs[0])
        #math_008.Value -> math_009.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_008.outputs[0], math_009.inputs[0])
        #math_007.Value -> math_015.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_007.outputs[0], math_015.inputs[0])
        #separate_color_001.Red -> math_005.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(separate_color_001.outputs[0], math_005.inputs[0])
        #math_005.Value -> math_013.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_005.outputs[0], math_013.inputs[1])
        #combine_color.Color -> separate_color_001.Color
        restorenmapandglossfromed_dummy_dumptextures.links.new(combine_color.outputs[0], separate_color_001.inputs[0])
        #math_012.Value -> math_019.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_012.outputs[0], math_019.inputs[1])
        #math_022.Value -> math_012.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_022.outputs[0], math_012.inputs[1])
        #math_014.Value -> math_006.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_014.outputs[0], math_006.inputs[1])
        #math_018.Value -> math_005.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_018.outputs[0], math_005.inputs[1])
        #math_005.Value -> math_019.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_005.outputs[0], math_019.inputs[0])
        #math_007.Value -> math_021.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_007.outputs[0], math_021.inputs[0])
        #math_006.Value -> math_023.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_006.outputs[0], math_023.inputs[0])
        #math_012.Value -> math_020.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_012.outputs[0], math_020.inputs[1])
        #math_021.Value -> math_008.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_021.outputs[0], math_008.inputs[0])
        #math_005.Value -> math_013.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_005.outputs[0], math_013.inputs[0])
        #separate_color_002.Green -> math_014.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(separate_color_002.outputs[1], math_014.inputs[0])
        #math_006.Value -> math_023.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_006.outputs[0], math_023.inputs[1])
        #math_004.Value -> math_007.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_004.outputs[0], math_007.inputs[1])
        #math_016.Value -> math_017.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_016.outputs[0], math_017.inputs[0])
        #math_010.Value -> clamp_001.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_010.outputs[0], clamp_001.inputs[0])
        #invert_002.Color -> combine_color_001.Green
        restorenmapandglossfromed_dummy_dumptextures.links.new(invert_002.outputs[0], combine_color_001.inputs[1])
        #math_019.Value -> math_003.Value
        restorenmapandglossfromed_dummy_dumptextures.links.new(math_019.outputs[0], math_003.inputs[0])
        #separate_color_003.Blue -> combine_color.Green
        restorenmapandglossfromed_dummy_dumptextures.links.new(separate_color_003.outputs[2], combine_color.inputs[1])
        #group_input.alpha from _bump -> combine_color.Red
        restorenmapandglossfromed_dummy_dumptextures.links.new(group_input.outputs[1], combine_color.inputs[0])
        #group_input._bump# texture -> separate_color_002.Color
        restorenmapandglossfromed_dummy_dumptextures.links.new(group_input.outputs[2], separate_color_002.inputs[0])
        #group_input._bump texture -> separate_color_003.Color
        restorenmapandglossfromed_dummy_dumptextures.links.new(group_input.outputs[0], separate_color_003.inputs[0])
        #reroute_002.Output -> group_output.Gloss from _bump R
        restorenmapandglossfromed_dummy_dumptextures.links.new(reroute_002.outputs[0], group_output.inputs[0])
        #combine_color_001.Color -> group_output.Normal Map Output
        restorenmapandglossfromed_dummy_dumptextures.links.new(combine_color_001.outputs[0], group_output.inputs[1])
        #separate_color_003.Red -> reroute_002.Input
        restorenmapandglossfromed_dummy_dumptextures.links.new(separate_color_003.outputs[0], reroute_002.inputs[0])
        #clamp_002.Result -> combine_color_001.Blue
        restorenmapandglossfromed_dummy_dumptextures.links.new(clamp_002.outputs[0], combine_color_001.inputs[2])
        return restorenmapandglossfromed_dummy_dumptextures

    restorenmapandglossfromed_dummy_dumptextures = restorenmapandglossfromed_dummy_dumptextures_node_group()

    #initialize RestoreNMapAndGlossFromDetail_bumpTextures.003 node group
    def restorenmapandglossfromdetail_bumptextures_003_node_group():

        existing = bpy.data.node_groups.get("RestoreNMapAndGlossFromDetail_bumpTextures.003")
        if existing is not None:
            return existing
        restorenmapandglossfromdetail_bumptextures_003 = bpy.data.node_groups.new(type='ShaderNodeTree', name="RestoreNMapAndGlossFromDetail_bumpTextures.003")

        #initialize restorenmapandglossfromdetail_bumptextures_003 nodes
        #node Reroute
        reroute = restorenmapandglossfromdetail_bumptextures_003.nodes.new("NodeReroute")
        reroute.name = "Reroute"
        #node Reroute.002
        reroute_002_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("NodeReroute")
        reroute_002_1.name = "Reroute.002"
        #node Group Output
        group_output_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("NodeGroupOutput")
        group_output_1.name = "Group Output"
        group_output_1.is_active_output = True
        #restorenmapandglossfromdetail_bumptextures_003 outputs
        #output Gloss from _bump R
        compat.new_group_socket(restorenmapandglossfromdetail_bumptextures_003, 'OUTPUT', 'NodeSocketFloat', "Gloss from _bump R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Normal Map Output
        compat.new_group_socket(restorenmapandglossfromdetail_bumptextures_003, 'OUTPUT', 'NodeSocketVector', "Normal Map Output", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Separate Color.003
        separate_color_003_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_003_1.name = "Separate Color.003"
        separate_color_003_1.mode = 'RGB'

        #node Group Input
        group_input_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("NodeGroupInput")
        group_input_1.name = "Group Input"
        #restorenmapandglossfromdetail_bumptextures_003 inputs
        #input _bump texture
        compat.new_group_socket(restorenmapandglossfromdetail_bumptextures_003, 'INPUT', 'NodeSocketColor', "_bump texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input alpha from _bump
        compat.new_group_socket(restorenmapandglossfromdetail_bumptextures_003, 'INPUT', 'NodeSocketFloatFactor', "alpha from _bump", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)

        #input _bump# texture
        compat.new_group_socket(restorenmapandglossfromdetail_bumptextures_003, 'INPUT', 'NodeSocketColor', "_bump# texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input Convert Y normal
        compat.new_group_socket(restorenmapandglossfromdetail_bumptextures_003, 'INPUT', 'NodeSocketFloatFactor', "Convert Y normal", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)



        #node Math.014
        math_014_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_014_1.name = "Math.014"
        math_014_1.operation = 'SUBTRACT'
        math_014_1.use_clamp = False
        #Value_001
        math_014_1.inputs[1].default_value = 1.0
        #Value_002
        math_014_1.inputs[2].default_value = 0.5

        #node Math.018
        math_018_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_018_1.name = "Math.018"
        math_018_1.operation = 'SUBTRACT'
        math_018_1.use_clamp = False
        #Value_001
        math_018_1.inputs[1].default_value = 1.0
        #Value_002
        math_018_1.inputs[2].default_value = 0.5

        #node Math.004
        math_004_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_004_1.name = "Math.004"
        math_004_1.operation = 'SUBTRACT'
        math_004_1.use_clamp = False
        #Value_001
        math_004_1.inputs[1].default_value = 1.0
        #Value_002
        math_004_1.inputs[2].default_value = 0.5

        #node Math.007
        math_007_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_007_1.name = "Math.007"
        math_007_1.operation = 'ADD'
        math_007_1.use_clamp = False
        #Value_002
        math_007_1.inputs[2].default_value = 0.5

        #node Math.006
        math_006_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_006_1.name = "Math.006"
        math_006_1.operation = 'ADD'
        math_006_1.use_clamp = False
        #Value_002
        math_006_1.inputs[2].default_value = 0.5

        #node Math.005
        math_005_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_005_1.name = "Math.005"
        math_005_1.operation = 'ADD'
        math_005_1.use_clamp = False
        #Value_002
        math_005_1.inputs[2].default_value = 0.5

        #node Separate Color.001
        separate_color_001_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_001_1.name = "Separate Color.001"
        separate_color_001_1.mode = 'RGB'

        #node Math.016
        math_016_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_016_1.name = "Math.016"
        math_016_1.operation = 'ADD'
        math_016_1.use_clamp = False
        #Value_002
        math_016_1.inputs[2].default_value = 0.5

        #node Math.017
        math_017_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_017_1.name = "Math.017"
        math_017_1.operation = 'ADD'
        math_017_1.use_clamp = False
        #Value_002
        math_017_1.inputs[2].default_value = 0.5

        #node Math.022
        math_022_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_022_1.name = "Math.022"
        math_022_1.operation = 'SQRT'
        math_022_1.use_clamp = False
        #Value_001
        math_022_1.inputs[1].default_value = 0.5
        #Value_002
        math_022_1.inputs[2].default_value = 0.5

        #node Math.012
        math_012_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_012_1.name = "Math.012"
        math_012_1.operation = 'DIVIDE'
        math_012_1.use_clamp = False
        #Value_002
        math_012_1.inputs[2].default_value = 0.5

        #node Value
        value_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeValue")
        value_1.name = "Value"

        value_1.outputs[0].default_value = 1.0
        #node Math.021
        math_021_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_021_1.name = "Math.021"
        math_021_1.operation = 'MULTIPLY'
        math_021_1.use_clamp = False
        #Value_002
        math_021_1.inputs[2].default_value = 0.5

        #node Math.020
        math_020_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_020_1.name = "Math.020"
        math_020_1.operation = 'MULTIPLY'
        math_020_1.use_clamp = False
        #Value_002
        math_020_1.inputs[2].default_value = 0.5

        #node Math.019
        math_019_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_019_1.name = "Math.019"
        math_019_1.operation = 'MULTIPLY'
        math_019_1.use_clamp = False
        #Value_002
        math_019_1.inputs[2].default_value = 0.5

        #node Math.015
        math_015_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_015_1.name = "Math.015"
        math_015_1.operation = 'MULTIPLY'
        math_015_1.use_clamp = False
        #Value_002
        math_015_1.inputs[2].default_value = 0.5

        #node Math.023
        math_023_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_023_1.name = "Math.023"
        math_023_1.operation = 'MULTIPLY'
        math_023_1.use_clamp = False
        #Value_002
        math_023_1.inputs[2].default_value = 0.5

        #node Math.013
        math_013_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_013_1.name = "Math.013"
        math_013_1.operation = 'MULTIPLY'
        math_013_1.use_clamp = False
        #Value_002
        math_013_1.inputs[2].default_value = 0.5

        #node Math.008
        math_008_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_008_1.name = "Math.008"
        math_008_1.operation = 'MULTIPLY'
        math_008_1.use_clamp = False
        #Value_001
        math_008_1.inputs[1].default_value = 0.5
        #Value_002
        math_008_1.inputs[2].default_value = 0.5

        #node Math.002
        math_002_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_002_1.name = "Math.002"
        math_002_1.operation = 'MULTIPLY'
        math_002_1.use_clamp = False
        #Value_001
        math_002_1.inputs[1].default_value = 0.5
        #Value_002
        math_002_1.inputs[2].default_value = 0.5

        #node Math.003
        math_003_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_003_1.name = "Math.003"
        math_003_1.operation = 'MULTIPLY'
        math_003_1.use_clamp = False
        #Value_001
        math_003_1.inputs[1].default_value = 0.5
        #Value_002
        math_003_1.inputs[2].default_value = 0.5

        #node Math.011
        math_011_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_011_1.name = "Math.011"
        math_011_1.operation = 'ADD'
        math_011_1.use_clamp = False
        #Value_001
        math_011_1.inputs[1].default_value = 0.5
        #Value_002
        math_011_1.inputs[2].default_value = 0.5

        #node Clamp.003
        clamp_003_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeClamp")
        clamp_003_1.name = "Clamp.003"
        clamp_003_1.clamp_type = 'MINMAX'
        #Min
        clamp_003_1.inputs[1].default_value = 0.0
        #Max
        clamp_003_1.inputs[2].default_value = 1.0

        #node Math.010
        math_010_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_010_1.name = "Math.010"
        math_010_1.operation = 'ADD'
        math_010_1.use_clamp = False
        #Value_001
        math_010_1.inputs[1].default_value = 0.5
        #Value_002
        math_010_1.inputs[2].default_value = 0.5

        #node Clamp.001
        clamp_001_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeClamp")
        clamp_001_1.name = "Clamp.001"
        clamp_001_1.clamp_type = 'MINMAX'
        #Min
        clamp_001_1.inputs[1].default_value = 0.0
        #Max
        clamp_001_1.inputs[2].default_value = 1.0

        #node Math.009
        math_009_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeMath")
        math_009_1.name = "Math.009"
        math_009_1.operation = 'ADD'
        math_009_1.use_clamp = False
        #Value_001
        math_009_1.inputs[1].default_value = 0.5
        #Value_002
        math_009_1.inputs[2].default_value = 0.5

        #node Reroute.001
        reroute_001 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("NodeReroute")
        reroute_001.name = "Reroute.001"
        #node Reroute.003
        reroute_003 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("NodeReroute")
        reroute_003.name = "Reroute.003"
        #node Combine Color
        combine_color_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeCombineColor")
        combine_color_1.name = "Combine Color"
        combine_color_1.mode = 'RGB'

        #node Separate Color.002
        separate_color_002_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_002_1.name = "Separate Color.002"
        separate_color_002_1.mode = 'RGB'

        #node Clamp.002
        clamp_002_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeClamp")
        clamp_002_1.name = "Clamp.002"
        clamp_002_1.clamp_type = 'MINMAX'
        #Min
        clamp_002_1.inputs[1].default_value = 0.0
        #Max
        clamp_002_1.inputs[2].default_value = 1.0

        #node Invert.002
        invert_002_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeInvert")
        invert_002_1.name = "Invert.002"

        #node Combine Color.001
        combine_color_001_1 = restorenmapandglossfromdetail_bumptextures_003.nodes.new("ShaderNodeCombineColor")
        combine_color_001_1.name = "Combine Color.001"
        combine_color_001_1.mode = 'RGB'


        #Set locations
        reroute.location = (-2359.5068359375, -710.1162109375)
        reroute_002_1.location = (-2100.0, 520.0)
        group_output_1.location = (2640.0, 580.0)
        separate_color_003_1.location = (-2440.0, 40.0)
        group_input_1.location = (-2800.0, -220.0)
        math_014_1.location = (-1460.0, -360.0)
        math_018_1.location = (-1460.0, -200.0)
        math_004_1.location = (-1460.0, -520.0)
        math_007_1.location = (-900.0, -420.0)
        math_006_1.location = (-900.0, -260.0)
        math_005_1.location = (-900.0, -100.0)
        separate_color_001_1.location = (-1460.0, 80.0)
        math_016_1.location = (-240.0, 140.0)
        math_017_1.location = (20.0, 220.0)
        math_022_1.location = (220.0, 300.0)
        math_012_1.location = (460.0, 520.0)
        value_1.location = (40.0, 440.0)
        math_021_1.location = (1040.0, -340.0)
        math_020_1.location = (1040.0, -180.0)
        math_019_1.location = (1040.0, -20.0)
        math_015_1.location = (-340.0, -300.0)
        math_023_1.location = (-460.0, -140.0)
        math_013_1.location = (-620.0, 20.0)
        math_008_1.location = (1200.0, -340.0)
        math_002_1.location = (1200.0, -180.0)
        math_003_1.location = (1200.0, -20.0)
        math_011_1.location = (1360.0, -20.0)
        clamp_003_1.location = (1520.0, -20.0)
        math_010_1.location = (1360.0, -180.0)
        clamp_001_1.location = (1520.0, -180.0)
        math_009_1.location = (1360.0, -340.0)
        reroute_001.location = (480.0, -720.0)
        reroute_003.location = (1660.0, -720.0)
        combine_color_1.location = (-1700.0, 80.0)
        separate_color_002_1.location = (-1700.0, -420.0)
        clamp_002_1.location = (1520.0, -340.0)
        invert_002_1.location = (1740.0, -220.0)
        combine_color_001_1.location = (2220.0, -140.0)

        #Set dimensions
        reroute.width, reroute.height = 100.0, 100.0
        reroute_002_1.width, reroute_002_1.height = 100.0, 100.0
        group_output_1.width, group_output_1.height = 140.0, 100.0
        separate_color_003_1.width, separate_color_003_1.height = 140.0, 100.0
        group_input_1.width, group_input_1.height = 140.0, 100.0
        math_014_1.width, math_014_1.height = 140.0, 100.0
        math_018_1.width, math_018_1.height = 140.0, 100.0
        math_004_1.width, math_004_1.height = 140.0, 100.0
        math_007_1.width, math_007_1.height = 140.0, 100.0
        math_006_1.width, math_006_1.height = 140.0, 100.0
        math_005_1.width, math_005_1.height = 140.0, 100.0
        separate_color_001_1.width, separate_color_001_1.height = 140.0, 100.0
        math_016_1.width, math_016_1.height = 140.0, 100.0
        math_017_1.width, math_017_1.height = 140.0, 100.0
        math_022_1.width, math_022_1.height = 140.0, 100.0
        math_012_1.width, math_012_1.height = 140.0, 100.0
        value_1.width, value_1.height = 140.0, 100.0
        math_021_1.width, math_021_1.height = 140.0, 100.0
        math_020_1.width, math_020_1.height = 140.0, 100.0
        math_019_1.width, math_019_1.height = 140.0, 100.0
        math_015_1.width, math_015_1.height = 140.0, 100.0
        math_023_1.width, math_023_1.height = 140.0, 100.0
        math_013_1.width, math_013_1.height = 140.0, 100.0
        math_008_1.width, math_008_1.height = 140.0, 100.0
        math_002_1.width, math_002_1.height = 140.0, 100.0
        math_003_1.width, math_003_1.height = 140.0, 100.0
        math_011_1.width, math_011_1.height = 140.0, 100.0
        clamp_003_1.width, clamp_003_1.height = 140.0, 100.0
        math_010_1.width, math_010_1.height = 140.0, 100.0
        clamp_001_1.width, clamp_001_1.height = 140.0, 100.0
        math_009_1.width, math_009_1.height = 140.0, 100.0
        reroute_001.width, reroute_001.height = 100.0, 100.0
        reroute_003.width, reroute_003.height = 100.0, 100.0
        combine_color_1.width, combine_color_1.height = 140.0, 100.0
        separate_color_002_1.width, separate_color_002_1.height = 140.0, 100.0
        clamp_002_1.width, clamp_002_1.height = 140.0, 100.0
        invert_002_1.width, invert_002_1.height = 140.0, 100.0
        combine_color_001_1.width, combine_color_001_1.height = 140.0, 100.0

        #initialize restorenmapandglossfromdetail_bumptextures_003 links
        #clamp_001_1.Result -> invert_002_1.Color
        restorenmapandglossfromdetail_bumptextures_003.links.new(clamp_001_1.outputs[0], invert_002_1.inputs[1])
        #math_007_1.Value -> math_015_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_007_1.outputs[0], math_015_1.inputs[1])
        #math_012_1.Value -> math_021_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_012_1.outputs[0], math_021_1.inputs[1])
        #separate_color_002_1.Red -> math_018_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(separate_color_002_1.outputs[0], math_018_1.inputs[0])
        #math_009_1.Value -> clamp_002_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_009_1.outputs[0], clamp_002_1.inputs[0])
        #math_015_1.Value -> math_017_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_015_1.outputs[0], math_017_1.inputs[1])
        #math_020_1.Value -> math_002_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_020_1.outputs[0], math_002_1.inputs[0])
        #separate_color_003_1.Green -> combine_color_1.Blue
        restorenmapandglossfromdetail_bumptextures_003.links.new(separate_color_003_1.outputs[1], combine_color_1.inputs[2])
        #separate_color_001_1.Blue -> math_007_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(separate_color_001_1.outputs[2], math_007_1.inputs[0])
        #math_023_1.Value -> math_016_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_023_1.outputs[0], math_016_1.inputs[1])
        #math_013_1.Value -> math_016_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_013_1.outputs[0], math_016_1.inputs[0])
        #value_1.Value -> math_012_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(value_1.outputs[0], math_012_1.inputs[0])
        #separate_color_001_1.Green -> math_006_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(separate_color_001_1.outputs[1], math_006_1.inputs[0])
        #math_011_1.Value -> clamp_003_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_011_1.outputs[0], clamp_003_1.inputs[0])
        #math_003_1.Value -> math_011_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_003_1.outputs[0], math_011_1.inputs[0])
        #clamp_003_1.Result -> combine_color_001_1.Red
        restorenmapandglossfromdetail_bumptextures_003.links.new(clamp_003_1.outputs[0], combine_color_001_1.inputs[0])
        #separate_color_002_1.Blue -> math_004_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(separate_color_002_1.outputs[2], math_004_1.inputs[0])
        #math_017_1.Value -> math_022_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_017_1.outputs[0], math_022_1.inputs[0])
        #math_006_1.Value -> math_020_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_006_1.outputs[0], math_020_1.inputs[0])
        #math_002_1.Value -> math_010_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_002_1.outputs[0], math_010_1.inputs[0])
        #math_008_1.Value -> math_009_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_008_1.outputs[0], math_009_1.inputs[0])
        #math_007_1.Value -> math_015_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_007_1.outputs[0], math_015_1.inputs[0])
        #separate_color_001_1.Red -> math_005_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(separate_color_001_1.outputs[0], math_005_1.inputs[0])
        #math_005_1.Value -> math_013_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_005_1.outputs[0], math_013_1.inputs[1])
        #combine_color_1.Color -> separate_color_001_1.Color
        restorenmapandglossfromdetail_bumptextures_003.links.new(combine_color_1.outputs[0], separate_color_001_1.inputs[0])
        #math_012_1.Value -> math_019_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_012_1.outputs[0], math_019_1.inputs[1])
        #math_022_1.Value -> math_012_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_022_1.outputs[0], math_012_1.inputs[1])
        #math_014_1.Value -> math_006_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_014_1.outputs[0], math_006_1.inputs[1])
        #math_018_1.Value -> math_005_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_018_1.outputs[0], math_005_1.inputs[1])
        #math_005_1.Value -> math_019_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_005_1.outputs[0], math_019_1.inputs[0])
        #math_007_1.Value -> math_021_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_007_1.outputs[0], math_021_1.inputs[0])
        #math_006_1.Value -> math_023_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_006_1.outputs[0], math_023_1.inputs[0])
        #math_012_1.Value -> math_020_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_012_1.outputs[0], math_020_1.inputs[1])
        #math_021_1.Value -> math_008_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_021_1.outputs[0], math_008_1.inputs[0])
        #math_005_1.Value -> math_013_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_005_1.outputs[0], math_013_1.inputs[0])
        #separate_color_002_1.Green -> math_014_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(separate_color_002_1.outputs[1], math_014_1.inputs[0])
        #math_006_1.Value -> math_023_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_006_1.outputs[0], math_023_1.inputs[1])
        #math_004_1.Value -> math_007_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_004_1.outputs[0], math_007_1.inputs[1])
        #math_016_1.Value -> math_017_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_016_1.outputs[0], math_017_1.inputs[0])
        #math_010_1.Value -> clamp_001_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_010_1.outputs[0], clamp_001_1.inputs[0])
        #invert_002_1.Color -> combine_color_001_1.Green
        restorenmapandglossfromdetail_bumptextures_003.links.new(invert_002_1.outputs[0], combine_color_001_1.inputs[1])
        #math_019_1.Value -> math_003_1.Value
        restorenmapandglossfromdetail_bumptextures_003.links.new(math_019_1.outputs[0], math_003_1.inputs[0])
        #separate_color_003_1.Blue -> combine_color_1.Green
        restorenmapandglossfromdetail_bumptextures_003.links.new(separate_color_003_1.outputs[2], combine_color_1.inputs[1])
        #group_input_1.alpha from _bump -> combine_color_1.Red
        restorenmapandglossfromdetail_bumptextures_003.links.new(group_input_1.outputs[1], combine_color_1.inputs[0])
        #group_input_1._bump# texture -> separate_color_002_1.Color
        restorenmapandglossfromdetail_bumptextures_003.links.new(group_input_1.outputs[2], separate_color_002_1.inputs[0])
        #group_input_1._bump texture -> separate_color_003_1.Color
        restorenmapandglossfromdetail_bumptextures_003.links.new(group_input_1.outputs[0], separate_color_003_1.inputs[0])
        #reroute_002_1.Output -> group_output_1.Gloss from _bump R
        restorenmapandglossfromdetail_bumptextures_003.links.new(reroute_002_1.outputs[0], group_output_1.inputs[0])
        #combine_color_001_1.Color -> group_output_1.Normal Map Output
        restorenmapandglossfromdetail_bumptextures_003.links.new(combine_color_001_1.outputs[0], group_output_1.inputs[1])
        #group_input_1.Convert Y normal -> reroute.Input
        restorenmapandglossfromdetail_bumptextures_003.links.new(group_input_1.outputs[3], reroute.inputs[0])
        #reroute.Output -> reroute_001.Input
        restorenmapandglossfromdetail_bumptextures_003.links.new(reroute.outputs[0], reroute_001.inputs[0])
        #reroute_003.Output -> invert_002_1.Fac
        restorenmapandglossfromdetail_bumptextures_003.links.new(reroute_003.outputs[0], invert_002_1.inputs[0])
        #separate_color_003_1.Red -> reroute_002_1.Input
        restorenmapandglossfromdetail_bumptextures_003.links.new(separate_color_003_1.outputs[0], reroute_002_1.inputs[0])
        #reroute_001.Output -> reroute_003.Input
        restorenmapandglossfromdetail_bumptextures_003.links.new(reroute_001.outputs[0], reroute_003.inputs[0])
        #clamp_002_1.Result -> combine_color_001_1.Blue
        restorenmapandglossfromdetail_bumptextures_003.links.new(clamp_002_1.outputs[0], combine_color_001_1.inputs[2])
        return restorenmapandglossfromdetail_bumptextures_003

    restorenmapandglossfromdetail_bumptextures_003 = restorenmapandglossfromdetail_bumptextures_003_node_group()

    #initialize RestoreNMapAndGlossFrom_bumpTextures.003 node group
    def restorenmapandglossfrom_bumptextures_003_node_group():

        existing = bpy.data.node_groups.get("RestoreNMapAndGlossFrom_bumpTextures.003")
        if existing is not None:
            return existing
        restorenmapandglossfrom_bumptextures_003 = bpy.data.node_groups.new(type='ShaderNodeTree', name="RestoreNMapAndGlossFrom_bumpTextures.003")

        #initialize restorenmapandglossfrom_bumptextures_003 nodes
        #node Reroute
        reroute_1 = restorenmapandglossfrom_bumptextures_003.nodes.new("NodeReroute")
        reroute_1.name = "Reroute"
        #node Reroute.002
        reroute_002_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("NodeReroute")
        reroute_002_2.name = "Reroute.002"
        #node Separate Color.003
        separate_color_003_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_003_2.name = "Separate Color.003"
        separate_color_003_2.mode = 'RGB'

        #node Group Input
        group_input_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("NodeGroupInput")
        group_input_2.name = "Group Input"
        #restorenmapandglossfrom_bumptextures_003 inputs
        #input _bump texture
        compat.new_group_socket(restorenmapandglossfrom_bumptextures_003, 'INPUT', 'NodeSocketColor', "_bump texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input alpha from _bump
        compat.new_group_socket(restorenmapandglossfrom_bumptextures_003, 'INPUT', 'NodeSocketFloatFactor', "alpha from _bump", default_value=0.0, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)

        #input _bump# texture
        compat.new_group_socket(restorenmapandglossfrom_bumptextures_003, 'INPUT', 'NodeSocketColor', "_bump# texture", default_value=(0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0), attribute_domain='POINT', hide_value=True)

        #input Convert Y normal
        compat.new_group_socket(restorenmapandglossfrom_bumptextures_003, 'INPUT', 'NodeSocketFloatFactor', "Convert Y normal", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)



        #node Math.014
        math_014_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_014_2.name = "Math.014"
        math_014_2.operation = 'SUBTRACT'
        math_014_2.use_clamp = False
        #Value_001
        math_014_2.inputs[1].default_value = 1.0
        #Value_002
        math_014_2.inputs[2].default_value = 0.5

        #node Math.018
        math_018_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_018_2.name = "Math.018"
        math_018_2.operation = 'SUBTRACT'
        math_018_2.use_clamp = False
        #Value_001
        math_018_2.inputs[1].default_value = 1.0
        #Value_002
        math_018_2.inputs[2].default_value = 0.5

        #node Math.004
        math_004_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_004_2.name = "Math.004"
        math_004_2.operation = 'SUBTRACT'
        math_004_2.use_clamp = False
        #Value_001
        math_004_2.inputs[1].default_value = 1.0
        #Value_002
        math_004_2.inputs[2].default_value = 0.5

        #node Math.007
        math_007_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_007_2.name = "Math.007"
        math_007_2.operation = 'ADD'
        math_007_2.use_clamp = False
        #Value_002
        math_007_2.inputs[2].default_value = 0.5

        #node Math.006
        math_006_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_006_2.name = "Math.006"
        math_006_2.operation = 'ADD'
        math_006_2.use_clamp = False
        #Value_002
        math_006_2.inputs[2].default_value = 0.5

        #node Math.005
        math_005_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_005_2.name = "Math.005"
        math_005_2.operation = 'ADD'
        math_005_2.use_clamp = False
        #Value_002
        math_005_2.inputs[2].default_value = 0.5

        #node Separate Color.001
        separate_color_001_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_001_2.name = "Separate Color.001"
        separate_color_001_2.mode = 'RGB'

        #node Math.016
        math_016_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_016_2.name = "Math.016"
        math_016_2.operation = 'ADD'
        math_016_2.use_clamp = False
        #Value_002
        math_016_2.inputs[2].default_value = 0.5

        #node Math.017
        math_017_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_017_2.name = "Math.017"
        math_017_2.operation = 'ADD'
        math_017_2.use_clamp = False
        #Value_002
        math_017_2.inputs[2].default_value = 0.5

        #node Math.022
        math_022_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_022_2.name = "Math.022"
        math_022_2.operation = 'SQRT'
        math_022_2.use_clamp = False
        #Value_001
        math_022_2.inputs[1].default_value = 0.5
        #Value_002
        math_022_2.inputs[2].default_value = 0.5

        #node Math.012
        math_012_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_012_2.name = "Math.012"
        math_012_2.operation = 'DIVIDE'
        math_012_2.use_clamp = False
        #Value_002
        math_012_2.inputs[2].default_value = 0.5

        #node Value
        value_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeValue")
        value_2.name = "Value"

        value_2.outputs[0].default_value = 1.0
        #node Math.021
        math_021_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_021_2.name = "Math.021"
        math_021_2.operation = 'MULTIPLY'
        math_021_2.use_clamp = False
        #Value_002
        math_021_2.inputs[2].default_value = 0.5

        #node Math.020
        math_020_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_020_2.name = "Math.020"
        math_020_2.operation = 'MULTIPLY'
        math_020_2.use_clamp = False
        #Value_002
        math_020_2.inputs[2].default_value = 0.5

        #node Math.019
        math_019_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_019_2.name = "Math.019"
        math_019_2.operation = 'MULTIPLY'
        math_019_2.use_clamp = False
        #Value_002
        math_019_2.inputs[2].default_value = 0.5

        #node Math.015
        math_015_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_015_2.name = "Math.015"
        math_015_2.operation = 'MULTIPLY'
        math_015_2.use_clamp = False
        #Value_002
        math_015_2.inputs[2].default_value = 0.5

        #node Math.023
        math_023_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_023_2.name = "Math.023"
        math_023_2.operation = 'MULTIPLY'
        math_023_2.use_clamp = False
        #Value_002
        math_023_2.inputs[2].default_value = 0.5

        #node Math.013
        math_013_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_013_2.name = "Math.013"
        math_013_2.operation = 'MULTIPLY'
        math_013_2.use_clamp = False
        #Value_002
        math_013_2.inputs[2].default_value = 0.5

        #node Math.008
        math_008_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_008_2.name = "Math.008"
        math_008_2.operation = 'MULTIPLY'
        math_008_2.use_clamp = False
        #Value_001
        math_008_2.inputs[1].default_value = 0.5
        #Value_002
        math_008_2.inputs[2].default_value = 0.5

        #node Math.002
        math_002_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_002_2.name = "Math.002"
        math_002_2.operation = 'MULTIPLY'
        math_002_2.use_clamp = False
        #Value_001
        math_002_2.inputs[1].default_value = 0.5
        #Value_002
        math_002_2.inputs[2].default_value = 0.5

        #node Math.003
        math_003_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_003_2.name = "Math.003"
        math_003_2.operation = 'MULTIPLY'
        math_003_2.use_clamp = False
        #Value_001
        math_003_2.inputs[1].default_value = 0.5
        #Value_002
        math_003_2.inputs[2].default_value = 0.5

        #node Math.011
        math_011_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_011_2.name = "Math.011"
        math_011_2.operation = 'ADD'
        math_011_2.use_clamp = False
        #Value_001
        math_011_2.inputs[1].default_value = 0.5
        #Value_002
        math_011_2.inputs[2].default_value = 0.5

        #node Clamp.003
        clamp_003_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeClamp")
        clamp_003_2.name = "Clamp.003"
        clamp_003_2.clamp_type = 'MINMAX'
        #Min
        clamp_003_2.inputs[1].default_value = 0.0
        #Max
        clamp_003_2.inputs[2].default_value = 1.0

        #node Math.010
        math_010_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_010_2.name = "Math.010"
        math_010_2.operation = 'ADD'
        math_010_2.use_clamp = False
        #Value_001
        math_010_2.inputs[1].default_value = 0.5
        #Value_002
        math_010_2.inputs[2].default_value = 0.5

        #node Clamp.001
        clamp_001_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeClamp")
        clamp_001_2.name = "Clamp.001"
        clamp_001_2.clamp_type = 'MINMAX'
        #Min
        clamp_001_2.inputs[1].default_value = 0.0
        #Max
        clamp_001_2.inputs[2].default_value = 1.0

        #node Math.009
        math_009_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeMath")
        math_009_2.name = "Math.009"
        math_009_2.operation = 'ADD'
        math_009_2.use_clamp = False
        #Value_001
        math_009_2.inputs[1].default_value = 0.5
        #Value_002
        math_009_2.inputs[2].default_value = 0.5

        #node Reroute.001
        reroute_001_1 = restorenmapandglossfrom_bumptextures_003.nodes.new("NodeReroute")
        reroute_001_1.name = "Reroute.001"
        #node Reroute.003
        reroute_003_1 = restorenmapandglossfrom_bumptextures_003.nodes.new("NodeReroute")
        reroute_003_1.name = "Reroute.003"
        #node Combine Color
        combine_color_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeCombineColor")
        combine_color_2.name = "Combine Color"
        combine_color_2.mode = 'RGB'

        #node Separate Color.002
        separate_color_002_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeSeparateColor")
        separate_color_002_2.name = "Separate Color.002"
        separate_color_002_2.mode = 'RGB'

        #node Clamp.002
        clamp_002_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeClamp")
        clamp_002_2.name = "Clamp.002"
        clamp_002_2.clamp_type = 'MINMAX'
        #Min
        clamp_002_2.inputs[1].default_value = 0.0
        #Max
        clamp_002_2.inputs[2].default_value = 1.0

        #node Combine Color.001
        combine_color_001_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeCombineColor")
        combine_color_001_2.name = "Combine Color.001"
        combine_color_001_2.mode = 'RGB'

        #node Group Output
        group_output_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("NodeGroupOutput")
        group_output_2.name = "Group Output"
        group_output_2.is_active_output = True
        #restorenmapandglossfrom_bumptextures_003 outputs
        #output Gloss from _bump R
        compat.new_group_socket(restorenmapandglossfrom_bumptextures_003, 'OUTPUT', 'NodeSocketFloat', "Gloss from _bump R", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Normal Map Output
        compat.new_group_socket(restorenmapandglossfrom_bumptextures_003, 'OUTPUT', 'NodeSocketVector', "Normal Map Output", default_value=(0.0, 0.0, 0.0), min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Invert.002
        invert_002_2 = restorenmapandglossfrom_bumptextures_003.nodes.new("ShaderNodeInvert")
        invert_002_2.name = "Invert.002"


        #Set locations
        reroute_1.location = (-2359.5068359375, -710.1162109375)
        reroute_002_2.location = (-2100.0, 520.0)
        separate_color_003_2.location = (-2440.0, 40.0)
        group_input_2.location = (-2800.0, -220.0)
        math_014_2.location = (-1460.0, -360.0)
        math_018_2.location = (-1460.0, -200.0)
        math_004_2.location = (-1460.0, -520.0)
        math_007_2.location = (-900.0, -420.0)
        math_006_2.location = (-900.0, -260.0)
        math_005_2.location = (-900.0, -100.0)
        separate_color_001_2.location = (-1460.0, 80.0)
        math_016_2.location = (-240.0, 140.0)
        math_017_2.location = (20.0, 220.0)
        math_022_2.location = (220.0, 300.0)
        math_012_2.location = (460.0, 520.0)
        value_2.location = (40.0, 440.0)
        math_021_2.location = (1040.0, -340.0)
        math_020_2.location = (1040.0, -180.0)
        math_019_2.location = (1040.0, -20.0)
        math_015_2.location = (-340.0, -300.0)
        math_023_2.location = (-460.0, -140.0)
        math_013_2.location = (-620.0, 20.0)
        math_008_2.location = (1200.0, -340.0)
        math_002_2.location = (1200.0, -180.0)
        math_003_2.location = (1200.0, -20.0)
        math_011_2.location = (1360.0, -20.0)
        clamp_003_2.location = (1520.0, -20.0)
        math_010_2.location = (1360.0, -180.0)
        clamp_001_2.location = (1520.0, -180.0)
        math_009_2.location = (1360.0, -340.0)
        reroute_001_1.location = (480.0, -720.0)
        reroute_003_1.location = (1660.0, -720.0)
        combine_color_2.location = (-1700.0, 80.0)
        separate_color_002_2.location = (-1700.0, -420.0)
        clamp_002_2.location = (1520.0, -340.0)
        combine_color_001_2.location = (2220.0, -140.0)
        group_output_2.location = (2640.0, 580.0)
        invert_002_2.location = (1760.0, -220.0)

        #Set dimensions
        reroute_1.width, reroute_1.height = 100.0, 100.0
        reroute_002_2.width, reroute_002_2.height = 100.0, 100.0
        separate_color_003_2.width, separate_color_003_2.height = 140.0, 100.0
        group_input_2.width, group_input_2.height = 140.0, 100.0
        math_014_2.width, math_014_2.height = 140.0, 100.0
        math_018_2.width, math_018_2.height = 140.0, 100.0
        math_004_2.width, math_004_2.height = 140.0, 100.0
        math_007_2.width, math_007_2.height = 140.0, 100.0
        math_006_2.width, math_006_2.height = 140.0, 100.0
        math_005_2.width, math_005_2.height = 140.0, 100.0
        separate_color_001_2.width, separate_color_001_2.height = 140.0, 100.0
        math_016_2.width, math_016_2.height = 140.0, 100.0
        math_017_2.width, math_017_2.height = 140.0, 100.0
        math_022_2.width, math_022_2.height = 140.0, 100.0
        math_012_2.width, math_012_2.height = 140.0, 100.0
        value_2.width, value_2.height = 140.0, 100.0
        math_021_2.width, math_021_2.height = 140.0, 100.0
        math_020_2.width, math_020_2.height = 140.0, 100.0
        math_019_2.width, math_019_2.height = 140.0, 100.0
        math_015_2.width, math_015_2.height = 140.0, 100.0
        math_023_2.width, math_023_2.height = 140.0, 100.0
        math_013_2.width, math_013_2.height = 140.0, 100.0
        math_008_2.width, math_008_2.height = 140.0, 100.0
        math_002_2.width, math_002_2.height = 140.0, 100.0
        math_003_2.width, math_003_2.height = 140.0, 100.0
        math_011_2.width, math_011_2.height = 140.0, 100.0
        clamp_003_2.width, clamp_003_2.height = 140.0, 100.0
        math_010_2.width, math_010_2.height = 140.0, 100.0
        clamp_001_2.width, clamp_001_2.height = 140.0, 100.0
        math_009_2.width, math_009_2.height = 140.0, 100.0
        reroute_001_1.width, reroute_001_1.height = 100.0, 100.0
        reroute_003_1.width, reroute_003_1.height = 100.0, 100.0
        combine_color_2.width, combine_color_2.height = 140.0, 100.0
        separate_color_002_2.width, separate_color_002_2.height = 140.0, 100.0
        clamp_002_2.width, clamp_002_2.height = 140.0, 100.0
        combine_color_001_2.width, combine_color_001_2.height = 140.0, 100.0
        group_output_2.width, group_output_2.height = 140.0, 100.0
        invert_002_2.width, invert_002_2.height = 140.0, 100.0

        #initialize restorenmapandglossfrom_bumptextures_003 links
        #clamp_001_2.Result -> invert_002_2.Color
        restorenmapandglossfrom_bumptextures_003.links.new(clamp_001_2.outputs[0], invert_002_2.inputs[1])
        #math_007_2.Value -> math_015_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_007_2.outputs[0], math_015_2.inputs[1])
        #math_012_2.Value -> math_021_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_012_2.outputs[0], math_021_2.inputs[1])
        #separate_color_002_2.Red -> math_018_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(separate_color_002_2.outputs[0], math_018_2.inputs[0])
        #math_009_2.Value -> clamp_002_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_009_2.outputs[0], clamp_002_2.inputs[0])
        #math_015_2.Value -> math_017_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_015_2.outputs[0], math_017_2.inputs[1])
        #math_020_2.Value -> math_002_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_020_2.outputs[0], math_002_2.inputs[0])
        #separate_color_003_2.Green -> combine_color_2.Blue
        restorenmapandglossfrom_bumptextures_003.links.new(separate_color_003_2.outputs[1], combine_color_2.inputs[2])
        #separate_color_001_2.Blue -> math_007_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(separate_color_001_2.outputs[2], math_007_2.inputs[0])
        #math_023_2.Value -> math_016_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_023_2.outputs[0], math_016_2.inputs[1])
        #math_013_2.Value -> math_016_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_013_2.outputs[0], math_016_2.inputs[0])
        #value_2.Value -> math_012_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(value_2.outputs[0], math_012_2.inputs[0])
        #separate_color_001_2.Green -> math_006_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(separate_color_001_2.outputs[1], math_006_2.inputs[0])
        #math_011_2.Value -> clamp_003_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_011_2.outputs[0], clamp_003_2.inputs[0])
        #math_003_2.Value -> math_011_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_003_2.outputs[0], math_011_2.inputs[0])
        #clamp_003_2.Result -> combine_color_001_2.Red
        restorenmapandglossfrom_bumptextures_003.links.new(clamp_003_2.outputs[0], combine_color_001_2.inputs[0])
        #separate_color_002_2.Blue -> math_004_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(separate_color_002_2.outputs[2], math_004_2.inputs[0])
        #math_017_2.Value -> math_022_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_017_2.outputs[0], math_022_2.inputs[0])
        #math_006_2.Value -> math_020_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_006_2.outputs[0], math_020_2.inputs[0])
        #math_002_2.Value -> math_010_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_002_2.outputs[0], math_010_2.inputs[0])
        #math_008_2.Value -> math_009_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_008_2.outputs[0], math_009_2.inputs[0])
        #math_007_2.Value -> math_015_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_007_2.outputs[0], math_015_2.inputs[0])
        #separate_color_001_2.Red -> math_005_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(separate_color_001_2.outputs[0], math_005_2.inputs[0])
        #math_005_2.Value -> math_013_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_005_2.outputs[0], math_013_2.inputs[1])
        #combine_color_2.Color -> separate_color_001_2.Color
        restorenmapandglossfrom_bumptextures_003.links.new(combine_color_2.outputs[0], separate_color_001_2.inputs[0])
        #math_012_2.Value -> math_019_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_012_2.outputs[0], math_019_2.inputs[1])
        #math_022_2.Value -> math_012_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_022_2.outputs[0], math_012_2.inputs[1])
        #math_014_2.Value -> math_006_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_014_2.outputs[0], math_006_2.inputs[1])
        #math_018_2.Value -> math_005_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_018_2.outputs[0], math_005_2.inputs[1])
        #math_005_2.Value -> math_019_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_005_2.outputs[0], math_019_2.inputs[0])
        #math_007_2.Value -> math_021_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_007_2.outputs[0], math_021_2.inputs[0])
        #math_006_2.Value -> math_023_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_006_2.outputs[0], math_023_2.inputs[0])
        #math_012_2.Value -> math_020_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_012_2.outputs[0], math_020_2.inputs[1])
        #math_021_2.Value -> math_008_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_021_2.outputs[0], math_008_2.inputs[0])
        #math_005_2.Value -> math_013_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_005_2.outputs[0], math_013_2.inputs[0])
        #separate_color_002_2.Green -> math_014_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(separate_color_002_2.outputs[1], math_014_2.inputs[0])
        #math_006_2.Value -> math_023_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_006_2.outputs[0], math_023_2.inputs[1])
        #math_004_2.Value -> math_007_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_004_2.outputs[0], math_007_2.inputs[1])
        #math_016_2.Value -> math_017_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_016_2.outputs[0], math_017_2.inputs[0])
        #math_010_2.Value -> clamp_001_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_010_2.outputs[0], clamp_001_2.inputs[0])
        #invert_002_2.Color -> combine_color_001_2.Green
        restorenmapandglossfrom_bumptextures_003.links.new(invert_002_2.outputs[0], combine_color_001_2.inputs[1])
        #math_019_2.Value -> math_003_2.Value
        restorenmapandglossfrom_bumptextures_003.links.new(math_019_2.outputs[0], math_003_2.inputs[0])
        #separate_color_003_2.Blue -> combine_color_2.Green
        restorenmapandglossfrom_bumptextures_003.links.new(separate_color_003_2.outputs[2], combine_color_2.inputs[1])
        #group_input_2.alpha from _bump -> combine_color_2.Red
        restorenmapandglossfrom_bumptextures_003.links.new(group_input_2.outputs[1], combine_color_2.inputs[0])
        #group_input_2._bump# texture -> separate_color_002_2.Color
        restorenmapandglossfrom_bumptextures_003.links.new(group_input_2.outputs[2], separate_color_002_2.inputs[0])
        #group_input_2._bump texture -> separate_color_003_2.Color
        restorenmapandglossfrom_bumptextures_003.links.new(group_input_2.outputs[0], separate_color_003_2.inputs[0])
        #reroute_002_2.Output -> group_output_2.Gloss from _bump R
        restorenmapandglossfrom_bumptextures_003.links.new(reroute_002_2.outputs[0], group_output_2.inputs[0])
        #combine_color_001_2.Color -> group_output_2.Normal Map Output
        restorenmapandglossfrom_bumptextures_003.links.new(combine_color_001_2.outputs[0], group_output_2.inputs[1])
        #group_input_2.Convert Y normal -> reroute_1.Input
        restorenmapandglossfrom_bumptextures_003.links.new(group_input_2.outputs[3], reroute_1.inputs[0])
        #reroute_1.Output -> reroute_001_1.Input
        restorenmapandglossfrom_bumptextures_003.links.new(reroute_1.outputs[0], reroute_001_1.inputs[0])
        #reroute_003_1.Output -> invert_002_2.Fac
        restorenmapandglossfrom_bumptextures_003.links.new(reroute_003_1.outputs[0], invert_002_2.inputs[0])
        #separate_color_003_2.Red -> reroute_002_2.Input
        restorenmapandglossfrom_bumptextures_003.links.new(separate_color_003_2.outputs[0], reroute_002_2.inputs[0])
        #reroute_001_1.Output -> reroute_003_1.Input
        restorenmapandglossfrom_bumptextures_003.links.new(reroute_001_1.outputs[0], reroute_003_1.inputs[0])
        #clamp_002_2.Result -> combine_color_001_2.Blue
        restorenmapandglossfrom_bumptextures_003.links.new(clamp_002_2.outputs[0], combine_color_001_2.inputs[2])
        return restorenmapandglossfrom_bumptextures_003

    restorenmapandglossfrom_bumptextures_003 = restorenmapandglossfrom_bumptextures_003_node_group()

    #initialize NodeGroup.035 node group
    def nodegroup_035_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.035")
        if existing is not None:
            return existing
        nodegroup_035 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.035")

        #initialize nodegroup_035 nodes
        #node Frame.008
        frame_008 = nodegroup_035.nodes.new("NodeFrame")
        frame_008.label = "Selector bump type"
        frame_008.name = "Frame.008"
        frame_008.label_size = 20
        frame_008.shrink = True

        #node Group Output
        group_output_3 = nodegroup_035.nodes.new("NodeGroupOutput")
        group_output_3.name = "Group Output"
        group_output_3.is_active_output = True
        #nodegroup_035 outputs
        #output Use:bump_name
        compat.new_group_socket(nodegroup_035, 'OUTPUT', 'NodeSocketFloat', "Use:bump_name", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output Use:
        compat.new_group_socket(nodegroup_035, 'OUTPUT', 'NodeSocketFloat', "Use:", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output None
        compat.new_group_socket(nodegroup_035, 'OUTPUT', 'NodeSocketFloat', "None", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group Input
        group_input_3 = nodegroup_035.nodes.new("NodeGroupInput")
        group_input_3.name = "Group Input"
        #nodegroup_035 inputs
        #input Value
        compat.new_group_socket(nodegroup_035, 'INPUT', 'NodeSocketFloat', "Value", default_value=1.0, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')



        #node Map Range
        map_range = nodegroup_035.nodes.new("ShaderNodeMapRange")
        map_range.name = "Map Range"
        map_range.clamp = True
        map_range.data_type = 'FLOAT'
        map_range.interpolation_type = 'SMOOTHERSTEP'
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

        #node Color Ramp
        color_ramp = nodegroup_035.nodes.new("ShaderNodeValToRGB")
        color_ramp.name = "Color Ramp"
        color_ramp.color_ramp.color_mode = 'RGB'
        color_ramp.color_ramp.hue_interpolation = 'NEAR'
        color_ramp.color_ramp.interpolation = 'LINEAR'

        #initialize color ramp elements
        color_ramp.color_ramp.elements.remove(color_ramp.color_ramp.elements[0])
        color_ramp_cre_0 = color_ramp.color_ramp.elements[0]
        color_ramp_cre_0.position = 0.0
        color_ramp_cre_0.alpha = 1.0
        color_ramp_cre_0.color = (1.0, 0.0, 0.0, 1.0)

        color_ramp_cre_1 = color_ramp.color_ramp.elements.new(0.5)
        color_ramp_cre_1.alpha = 1.0
        color_ramp_cre_1.color = (0.0, 1.0, 0.0, 1.0)

        color_ramp_cre_2 = color_ramp.color_ramp.elements.new(1.0)
        color_ramp_cre_2.alpha = 1.0
        color_ramp_cre_2.color = (0.0, 0.0, 1.0, 1.0)


        #node Separate Color.002
        separate_color_002_3 = nodegroup_035.nodes.new("ShaderNodeSeparateColor")
        separate_color_002_3.name = "Separate Color.002"
        separate_color_002_3.mode = 'RGB'

        #Set parents
        map_range.parent = frame_008
        color_ramp.parent = frame_008
        separate_color_002_3.parent = frame_008

        #Set locations
        frame_008.location = (-1940.8203125, 723.204833984375)
        group_output_3.location = (525.1796875, 0.0)
        group_input_3.location = (-504.8203125, 0.0)
        map_range.location = (1825.640625, -743.4097290039062)
        color_ramp.location = (1985.640625, -743.4097290039062)
        separate_color_002_3.location = (2245.640625, -743.4097290039062)

        #Set dimensions
        frame_008.width, frame_008.height = 620.0, 292.0
        group_output_3.width, group_output_3.height = 140.0, 100.0
        group_input_3.width, group_input_3.height = 140.0, 100.0
        map_range.width, map_range.height = 140.0, 100.0
        color_ramp.width, color_ramp.height = 240.0, 100.0
        separate_color_002_3.width, separate_color_002_3.height = 140.0, 100.0

        #initialize nodegroup_035 links
        #color_ramp.Color -> separate_color_002_3.Color
        nodegroup_035.links.new(color_ramp.outputs[0], separate_color_002_3.inputs[0])
        #map_range.Result -> color_ramp.Fac
        nodegroup_035.links.new(map_range.outputs[0], color_ramp.inputs[0])
        #group_input_3.Value -> map_range.Value
        nodegroup_035.links.new(group_input_3.outputs[0], map_range.inputs[0])
        #separate_color_002_3.Green -> group_output_3.Use:
        nodegroup_035.links.new(separate_color_002_3.outputs[1], group_output_3.inputs[1])
        #separate_color_002_3.Blue -> group_output_3.None
        nodegroup_035.links.new(separate_color_002_3.outputs[2], group_output_3.inputs[2])
        #separate_color_002_3.Red -> group_output_3.Use:bump_name
        nodegroup_035.links.new(separate_color_002_3.outputs[0], group_output_3.inputs[0])
        return nodegroup_035

    nodegroup_035 = nodegroup_035_node_group()

    #initialize NodeGroup.001 node group
    def nodegroup_001_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.001")
        if existing is not None:
            return existing
        nodegroup_001 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.001")

        #initialize nodegroup_001 nodes
        #node Math.048
        math_048 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_048.name = "Math.048"
        math_048.operation = 'GREATER_THAN'
        math_048.use_clamp = False
        #Value_001
        math_048.inputs[1].default_value = 0.8999999761581421
        #Value_002
        math_048.inputs[2].default_value = 0.5

        #node Math.049
        math_049 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_049.name = "Math.049"
        math_049.operation = 'GREATER_THAN'
        math_049.use_clamp = False
        #Value_001
        math_049.inputs[1].default_value = 1.899999976158142
        #Value_002
        math_049.inputs[2].default_value = 0.5

        #node Math.050
        math_050 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_050.name = "Math.050"
        math_050.operation = 'GREATER_THAN'
        math_050.use_clamp = False
        #Value_001
        math_050.inputs[1].default_value = 2.9000000953674316
        #Value_002
        math_050.inputs[2].default_value = 0.5

        #node Math.051
        math_051 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_051.name = "Math.051"
        math_051.operation = 'GREATER_THAN'
        math_051.use_clamp = False
        #Value_001
        math_051.inputs[1].default_value = 3.9000000953674316
        #Value_002
        math_051.inputs[2].default_value = 0.5

        #node Math.052
        math_052 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_052.name = "Math.052"
        math_052.operation = 'GREATER_THAN'
        math_052.use_clamp = False
        #Value_001
        math_052.inputs[1].default_value = 4.900000095367432
        #Value_002
        math_052.inputs[2].default_value = 0.5

        #node Math.053
        math_053 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_053.name = "Math.053"
        math_053.operation = 'GREATER_THAN'
        math_053.use_clamp = False
        #Value_001
        math_053.inputs[1].default_value = 5.900000095367432
        #Value_002
        math_053.inputs[2].default_value = 0.5

        #node Math.054
        math_054 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_054.name = "Math.054"
        math_054.operation = 'GREATER_THAN'
        math_054.use_clamp = False
        #Value_001
        math_054.inputs[1].default_value = 6.900000095367432
        #Value_002
        math_054.inputs[2].default_value = 0.5

        #node Math.055
        math_055 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_055.name = "Math.055"
        math_055.operation = 'GREATER_THAN'
        math_055.use_clamp = False
        #Value_001
        math_055.inputs[1].default_value = 7.900000095367432
        #Value_002
        math_055.inputs[2].default_value = 0.5

        #node Math.056
        math_056 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_056.name = "Math.056"
        math_056.operation = 'GREATER_THAN'
        math_056.use_clamp = False
        #Value_001
        math_056.inputs[1].default_value = 8.899999618530273
        #Value_002
        math_056.inputs[2].default_value = 0.5

        #node Math.057
        math_057 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_057.name = "Math.057"
        math_057.operation = 'GREATER_THAN'
        math_057.use_clamp = False
        #Value_001
        math_057.inputs[1].default_value = 9.899999618530273
        #Value_002
        math_057.inputs[2].default_value = 0.5

        #node Math.058
        math_058 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_058.name = "Math.058"
        math_058.operation = 'GREATER_THAN'
        math_058.use_clamp = False
        #Value_001
        math_058.inputs[1].default_value = 10.899999618530273
        #Value_002
        math_058.inputs[2].default_value = 0.5

        #node Math.059
        math_059 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_059.name = "Math.059"
        math_059.operation = 'GREATER_THAN'
        math_059.use_clamp = False
        #Value_001
        math_059.inputs[1].default_value = 11.899999618530273
        #Value_002
        math_059.inputs[2].default_value = 0.5

        #node Math.060
        math_060 = nodegroup_001.nodes.new("ShaderNodeMath")
        math_060.name = "Math.060"
        math_060.operation = 'GREATER_THAN'
        math_060.use_clamp = False
        #Value_001
        math_060.inputs[1].default_value = 12.899999618530273
        #Value_002
        math_060.inputs[2].default_value = 0.5

        #node Group Output
        group_output_4 = nodegroup_001.nodes.new("NodeGroupOutput")
        group_output_4.name = "Group Output"
        group_output_4.is_active_output = True
        #nodegroup_001 outputs
        #output 1
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "1", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 2
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "2", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 3
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "3", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 4
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "4", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 5
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "5", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 6
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "6", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 7
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "7", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 8
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "8", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 9
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "9", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 10
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "10", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 11
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "11", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 12
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "12", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')

        #output 13
        compat.new_group_socket(nodegroup_001, 'OUTPUT', 'NodeSocketFloat', "13", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT')



        #node Group Input
        group_input_4 = nodegroup_001.nodes.new("NodeGroupInput")
        group_input_4.name = "Group Input"
        #nodegroup_001 inputs
        #input Value
        compat.new_group_socket(nodegroup_001, 'INPUT', 'NodeSocketFloat', "Value", default_value=0.5, min_value=-10000.0, max_value=10000.0, attribute_domain='POINT')




        #Set locations
        math_048.location = (160.0, 280.0)
        math_049.location = (160.0, 100.0)
        math_050.location = (160.0, -80.0)
        math_051.location = (160.0, -260.0)
        math_052.location = (160.0, -440.0)
        math_053.location = (160.0, -620.0)
        math_054.location = (160.0, -800.0)
        math_055.location = (160.0, -980.0)
        math_056.location = (160.0, -1160.0)
        math_057.location = (160.0, -1340.0)
        math_058.location = (160.0, -1520.0)
        math_059.location = (160.0, -1700.0)
        math_060.location = (160.0, -1880.0)
        group_output_4.location = (1340.0, -660.0)
        group_input_4.location = (-860.0, -900.0)

        #Set dimensions
        math_048.width, math_048.height = 140.0, 100.0
        math_049.width, math_049.height = 140.0, 100.0
        math_050.width, math_050.height = 140.0, 100.0
        math_051.width, math_051.height = 140.0, 100.0
        math_052.width, math_052.height = 140.0, 100.0
        math_053.width, math_053.height = 140.0, 100.0
        math_054.width, math_054.height = 140.0, 100.0
        math_055.width, math_055.height = 140.0, 100.0
        math_056.width, math_056.height = 140.0, 100.0
        math_057.width, math_057.height = 140.0, 100.0
        math_058.width, math_058.height = 140.0, 100.0
        math_059.width, math_059.height = 140.0, 100.0
        math_060.width, math_060.height = 140.0, 100.0
        group_output_4.width, group_output_4.height = 140.0, 100.0
        group_input_4.width, group_input_4.height = 140.0, 100.0

        #initialize nodegroup_001 links
        #group_input_4.Value -> math_050.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_050.inputs[0])
        #group_input_4.Value -> math_048.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_048.inputs[0])
        #group_input_4.Value -> math_049.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_049.inputs[0])
        #math_048.Value -> group_output_4.1
        nodegroup_001.links.new(math_048.outputs[0], group_output_4.inputs[0])
        #math_049.Value -> group_output_4.2
        nodegroup_001.links.new(math_049.outputs[0], group_output_4.inputs[1])
        #math_050.Value -> group_output_4.3
        nodegroup_001.links.new(math_050.outputs[0], group_output_4.inputs[2])
        #math_051.Value -> group_output_4.4
        nodegroup_001.links.new(math_051.outputs[0], group_output_4.inputs[3])
        #math_052.Value -> group_output_4.5
        nodegroup_001.links.new(math_052.outputs[0], group_output_4.inputs[4])
        #math_053.Value -> group_output_4.6
        nodegroup_001.links.new(math_053.outputs[0], group_output_4.inputs[5])
        #math_054.Value -> group_output_4.7
        nodegroup_001.links.new(math_054.outputs[0], group_output_4.inputs[6])
        #math_055.Value -> group_output_4.8
        nodegroup_001.links.new(math_055.outputs[0], group_output_4.inputs[7])
        #math_056.Value -> group_output_4.9
        nodegroup_001.links.new(math_056.outputs[0], group_output_4.inputs[8])
        #math_057.Value -> group_output_4.10
        nodegroup_001.links.new(math_057.outputs[0], group_output_4.inputs[9])
        #math_058.Value -> group_output_4.11
        nodegroup_001.links.new(math_058.outputs[0], group_output_4.inputs[10])
        #math_059.Value -> group_output_4.12
        nodegroup_001.links.new(math_059.outputs[0], group_output_4.inputs[11])
        #group_input_4.Value -> math_051.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_051.inputs[0])
        #group_input_4.Value -> math_052.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_052.inputs[0])
        #group_input_4.Value -> math_053.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_053.inputs[0])
        #group_input_4.Value -> math_054.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_054.inputs[0])
        #group_input_4.Value -> math_055.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_055.inputs[0])
        #group_input_4.Value -> math_056.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_056.inputs[0])
        #group_input_4.Value -> math_057.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_057.inputs[0])
        #group_input_4.Value -> math_058.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_058.inputs[0])
        #group_input_4.Value -> math_059.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_059.inputs[0])
        #group_input_4.Value -> math_060.Value
        nodegroup_001.links.new(group_input_4.outputs[0], math_060.inputs[0])
        #math_060.Value -> group_output_4.13
        nodegroup_001.links.new(math_060.outputs[0], group_output_4.inputs[12])
        return nodegroup_001

    nodegroup_001 = nodegroup_001_node_group()

    #initialize NodeGroup node group
    def nodegroup_node_group():

        existing = bpy.data.node_groups.get("NodeGroup")
        if existing is not None:
            return existing
        nodegroup = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup")

        #initialize nodegroup nodes
        #node Frame.009
        frame_009 = nodegroup.nodes.new("NodeFrame")
        frame_009.label = "Crytek Ryse Remapping"
        frame_009.name = "Frame.009"
        frame_009.label_size = 20
        frame_009.shrink = True

        #node Frame.007
        frame_007 = nodegroup.nodes.new("NodeFrame")
        frame_007.label = "X-Ray Remapping (Hozar 2002 NET Online)"
        frame_007.name = "Frame.007"
        frame_007.label_size = 20
        frame_007.shrink = True

        #node Frame.003
        frame_003 = nodegroup.nodes.new("NodeFrame")
        frame_003.label = "Smoothness To Roughness (Square Rooted)"
        frame_003.name = "Frame.003"
        frame_003.label_size = 20
        frame_003.shrink = True

        #node Frame.002
        frame_002 = nodegroup.nodes.new("NodeFrame")
        frame_002.label = "Smoothness To Roughness"
        frame_002.name = "Frame.002"
        frame_002.label_size = 20
        frame_002.shrink = True

        #node Frame.001
        frame_001 = nodegroup.nodes.new("NodeFrame")
        frame_001.label = "CoD AW"
        frame_001.name = "Frame.001"
        frame_001.label_size = 20
        frame_001.shrink = True

        #node Frame
        frame = nodegroup.nodes.new("NodeFrame")
        frame.label = "CoD WWII"
        frame.name = "Frame"
        frame.label_size = 20
        frame.shrink = True

        #node Frame.006
        frame_006 = nodegroup.nodes.new("NodeFrame")
        frame_006.label = "X-Ray PBR Remapping (Xerxes1138)"
        frame_006.name = "Frame.006"
        frame_006.label_size = 20
        frame_006.shrink = True

        #node Frame.011
        frame_011 = nodegroup.nodes.new("NodeFrame")
        frame_011.label = "X-Ray PBR Remapping (Xerxes1138) (Square Rooted)"
        frame_011.name = "Frame.011"
        frame_011.label_size = 20
        frame_011.shrink = True

        #node Frame.012
        frame_012 = nodegroup.nodes.new("NodeFrame")
        frame_012.label = "X-Ray Remapping (Hozar 2002 NET Online) (Square Rooted)"
        frame_012.name = "Frame.012"
        frame_012.label_size = 20
        frame_012.shrink = True

        #node Frame.008
        frame_008_1 = nodegroup.nodes.new("NodeFrame")
        frame_008_1.label = "X-Ray Remapping (Hozar 2002 IX-Ray)"
        frame_008_1.name = "Frame.008"
        frame_008_1.label_size = 20
        frame_008_1.shrink = True

        #node Frame.013
        frame_013 = nodegroup.nodes.new("NodeFrame")
        frame_013.label = "X-Ray Remapping (Hozar 2002 IX-Ray) (Square Rooted)"
        frame_013.name = "Frame.013"
        frame_013.label_size = 20
        frame_013.shrink = True

        #node Frame.010
        frame_010 = nodegroup.nodes.new("NodeFrame")
        frame_010.label = "Crytek Ryse Remapping (Square Rooted)"
        frame_010.name = "Frame.010"
        frame_010.label_size = 20
        frame_010.shrink = True

        #node Frame.005
        frame_005 = nodegroup.nodes.new("NodeFrame")
        frame_005.label = "Perceptual Smoothness To Perceptual Roughness"
        frame_005.name = "Frame.005"
        frame_005.label_size = 20
        frame_005.shrink = True

        #node Frame.004
        frame_004 = nodegroup.nodes.new("NodeFrame")
        frame_004.label = "Perceptual Smoothness To Perceptual Roughness (Square Rooted)"
        frame_004.name = "Frame.004"
        frame_004.label_size = 20
        frame_004.shrink = True

        #node Math.029
        math_029 = nodegroup.nodes.new("ShaderNodeMath")
        math_029.name = "Math.029"
        math_029.operation = 'MULTIPLY'
        math_029.use_clamp = False
        #Value_001
        math_029.inputs[1].default_value = 0.699999988079071
        #Value_002
        math_029.inputs[2].default_value = 0.5

        #node Math.026
        math_026 = nodegroup.nodes.new("ShaderNodeMath")
        math_026.name = "Math.026"
        math_026.operation = 'SUBTRACT'
        math_026.use_clamp = False
        #Value
        math_026.inputs[0].default_value = 1.0
        #Value_002
        math_026.inputs[2].default_value = 0.5

        #node Math.022
        math_022_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_022_3.name = "Math.022"
        math_022_3.operation = 'SUBTRACT'
        math_022_3.use_clamp = False
        #Value
        math_022_3.inputs[0].default_value = 1.0
        #Value_002
        math_022_3.inputs[2].default_value = 0.5

        #node Math.023
        math_023_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_023_3.name = "Math.023"
        math_023_3.operation = 'MAXIMUM'
        math_023_3.use_clamp = False
        #Value
        math_023_3.inputs[0].default_value = 0.0
        #Value_002
        math_023_3.inputs[2].default_value = 0.5

        #node Math.014
        math_014_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_014_3.name = "Math.014"
        math_014_3.operation = 'SQRT'
        math_014_3.use_clamp = False
        #Value_001
        math_014_3.inputs[1].default_value = 0.5
        #Value_002
        math_014_3.inputs[2].default_value = 0.5

        #node Math.011
        math_011_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_011_3.name = "Math.011"
        math_011_3.operation = 'SUBTRACT'
        math_011_3.use_clamp = False
        #Value
        math_011_3.inputs[0].default_value = 1.0
        #Value_002
        math_011_3.inputs[2].default_value = 0.5

        #node Math.008
        math_008_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_008_3.name = "Math.008"
        math_008_3.operation = 'SUBTRACT'
        math_008_3.use_clamp = False
        #Value
        math_008_3.inputs[0].default_value = 1.0
        #Value_002
        math_008_3.inputs[2].default_value = 0.5

        #node Math.009
        math_009_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_009_3.name = "Math.009"
        math_009_3.operation = 'MULTIPLY'
        math_009_3.use_clamp = False
        #Value_002
        math_009_3.inputs[2].default_value = 0.5

        #node Math.004
        math_004_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_004_3.name = "Math.004"
        math_004_3.operation = 'ADD'
        math_004_3.use_clamp = False
        #Value
        math_004_3.inputs[0].default_value = 2.0
        #Value_002
        math_004_3.inputs[2].default_value = 0.5

        #node Math.005
        math_005_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_005_3.name = "Math.005"
        math_005_3.operation = 'DIVIDE'
        math_005_3.use_clamp = False
        #Value
        math_005_3.inputs[0].default_value = 2.0
        #Value_002
        math_005_3.inputs[2].default_value = 0.5

        #node Math.007
        math_007_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_007_3.name = "Math.007"
        math_007_3.operation = 'MULTIPLY'
        math_007_3.use_clamp = False
        #Value
        math_007_3.inputs[0].default_value = 16.0
        #Value_002
        math_007_3.inputs[2].default_value = 0.5

        #node Math.001
        math_001 = nodegroup.nodes.new("ShaderNodeMath")
        math_001.name = "Math.001"
        math_001.operation = 'ADD'
        math_001.use_clamp = False
        #Value
        math_001.inputs[0].default_value = 1.0
        #Value_002
        math_001.inputs[2].default_value = 0.5

        #node Math.002
        math_002_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_002_3.name = "Math.002"
        math_002_3.operation = 'DIVIDE'
        math_002_3.use_clamp = False
        #Value
        math_002_3.inputs[0].default_value = 2.0
        #Value_002
        math_002_3.inputs[2].default_value = 0.5

        #node Math.003
        math_003_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_003_3.name = "Math.003"
        math_003_3.operation = 'SQRT'
        math_003_3.use_clamp = False
        #Value_001
        math_003_3.inputs[1].default_value = 0.5
        #Value_002
        math_003_3.inputs[2].default_value = 0.5

        #node Math
        math = nodegroup.nodes.new("ShaderNodeMath")
        math.name = "Math"
        math.operation = 'MULTIPLY'
        math.use_clamp = False
        #Value
        math.inputs[0].default_value = 18.0
        #Value_002
        math.inputs[2].default_value = 0.5

        #node Math.006
        math_006_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_006_3.name = "Math.006"
        math_006_3.operation = 'SQRT'
        math_006_3.use_clamp = False
        #Value_001
        math_006_3.inputs[1].default_value = 0.5
        #Value_002
        math_006_3.inputs[2].default_value = 0.5

        #node Math.010
        math_010_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_010_3.name = "Math.010"
        math_010_3.operation = 'MAXIMUM'
        math_010_3.use_clamp = False
        #Value_001
        math_010_3.inputs[1].default_value = 0.0078119998797774315
        #Value_002
        math_010_3.inputs[2].default_value = 0.5

        #node Math.017
        math_017_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_017_3.name = "Math.017"
        math_017_3.operation = 'SUBTRACT'
        math_017_3.use_clamp = False
        #Value
        math_017_3.inputs[0].default_value = 1.0
        #Value_002
        math_017_3.inputs[2].default_value = 0.5

        #node Math.020
        math_020_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_020_3.name = "Math.020"
        math_020_3.operation = 'MAXIMUM'
        math_020_3.use_clamp = False
        #Value_001
        math_020_3.inputs[1].default_value = 0.05000000074505806
        #Value_002
        math_020_3.inputs[2].default_value = 0.5

        #node Math.034
        math_034 = nodegroup.nodes.new("ShaderNodeMath")
        math_034.name = "Math.034"
        math_034.operation = 'SUBTRACT'
        math_034.use_clamp = False
        #Value
        math_034.inputs[0].default_value = 1.0
        #Value_002
        math_034.inputs[2].default_value = 0.5

        #node Math.035
        math_035 = nodegroup.nodes.new("ShaderNodeMath")
        math_035.name = "Math.035"
        math_035.operation = 'MAXIMUM'
        math_035.use_clamp = False
        #Value_001
        math_035.inputs[1].default_value = 0.05000000074505806
        #Value_002
        math_035.inputs[2].default_value = 0.5

        #node Math.041
        math_041 = nodegroup.nodes.new("ShaderNodeMath")
        math_041.name = "Math.041"
        math_041.operation = 'SQRT'
        math_041.use_clamp = False
        #Value_001
        math_041.inputs[1].default_value = 0.5
        #Value_002
        math_041.inputs[2].default_value = 0.5

        #node Math.028
        math_028 = nodegroup.nodes.new("ShaderNodeMath")
        math_028.name = "Math.028"
        math_028.operation = 'MULTIPLY'
        math_028.use_clamp = False
        #Value
        math_028.inputs[0].default_value = 0.8999999761581421
        #Value_002
        math_028.inputs[2].default_value = 0.5

        #node Math.037
        math_037 = nodegroup.nodes.new("ShaderNodeMath")
        math_037.name = "Math.037"
        math_037.operation = 'MAXIMUM'
        math_037.use_clamp = False
        #Value
        math_037.inputs[0].default_value = 0.0
        #Value_002
        math_037.inputs[2].default_value = 0.5

        #node Math.036
        math_036 = nodegroup.nodes.new("ShaderNodeMath")
        math_036.name = "Math.036"
        math_036.operation = 'SUBTRACT'
        math_036.use_clamp = False
        #Value
        math_036.inputs[0].default_value = 1.0
        #Value_002
        math_036.inputs[2].default_value = 0.5

        #node Math.038
        math_038 = nodegroup.nodes.new("ShaderNodeMath")
        math_038.name = "Math.038"
        math_038.operation = 'MULTIPLY'
        math_038.use_clamp = False
        #Value
        math_038.inputs[0].default_value = 0.8999999761581421
        #Value_002
        math_038.inputs[2].default_value = 0.5

        #node Math.042
        math_042 = nodegroup.nodes.new("ShaderNodeMath")
        math_042.name = "Math.042"
        math_042.operation = 'SQRT'
        math_042.use_clamp = False
        #Value_001
        math_042.inputs[1].default_value = 0.5
        #Value_002
        math_042.inputs[2].default_value = 0.5

        #node Math.025
        math_025 = nodegroup.nodes.new("ShaderNodeMath")
        math_025.name = "Math.025"
        math_025.operation = 'MAXIMUM'
        math_025.use_clamp = False
        #Value
        math_025.inputs[0].default_value = 0.0
        #Value_002
        math_025.inputs[2].default_value = 0.5

        #node Math.045
        math_045 = nodegroup.nodes.new("ShaderNodeMath")
        math_045.name = "Math.045"
        math_045.operation = 'MULTIPLY'
        math_045.use_clamp = False
        #Value_002
        math_045.inputs[2].default_value = 0.5

        #node Reroute.001
        reroute_001_2 = nodegroup.nodes.new("NodeReroute")
        reroute_001_2.name = "Reroute.001"
        #node Reroute.002
        reroute_002_3 = nodegroup.nodes.new("NodeReroute")
        reroute_002_3.name = "Reroute.002"
        #node Math.044
        math_044 = nodegroup.nodes.new("ShaderNodeMath")
        math_044.name = "Math.044"
        math_044.operation = 'MULTIPLY'
        math_044.use_clamp = False
        #Value_002
        math_044.inputs[2].default_value = 0.5

        #node Mix
        mix = nodegroup.nodes.new("ShaderNodeMix")
        mix.name = "Mix"
        mix.blend_type = 'MIX'
        mix.clamp_factor = True
        mix.clamp_result = False
        mix.data_type = 'FLOAT'
        mix.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix.inputs[2].default_value = 0.20000000298023224
        #B_Float
        mix.inputs[3].default_value = 0.8999999761581421
        #A_Vector
        mix.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Math.040
        math_040 = nodegroup.nodes.new("ShaderNodeMath")
        math_040.name = "Math.040"
        math_040.operation = 'MAXIMUM'
        math_040.use_clamp = False
        #Value
        math_040.inputs[0].default_value = 0.0
        #Value_002
        math_040.inputs[2].default_value = 0.5

        #node Math.046
        math_046 = nodegroup.nodes.new("ShaderNodeMath")
        math_046.name = "Math.046"
        math_046.operation = 'MULTIPLY'
        math_046.use_clamp = False
        #Value_002
        math_046.inputs[2].default_value = 0.5

        #node Reroute.004
        reroute_004 = nodegroup.nodes.new("NodeReroute")
        reroute_004.name = "Reroute.004"
        #node Reroute.003
        reroute_003_2 = nodegroup.nodes.new("NodeReroute")
        reroute_003_2.name = "Reroute.003"
        #node Math.047
        math_047 = nodegroup.nodes.new("ShaderNodeMath")
        math_047.name = "Math.047"
        math_047.operation = 'MULTIPLY'
        math_047.use_clamp = False
        #Value_002
        math_047.inputs[2].default_value = 0.5

        #node Mix.001
        mix_001 = nodegroup.nodes.new("ShaderNodeMix")
        mix_001.name = "Mix.001"
        mix_001.blend_type = 'MIX'
        mix_001.clamp_factor = True
        mix_001.clamp_result = False
        mix_001.data_type = 'FLOAT'
        mix_001.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_001.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_001.inputs[2].default_value = 0.20000000298023224
        #B_Float
        mix_001.inputs[3].default_value = 0.8999999761581421
        #A_Vector
        mix_001.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_001.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_001.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_001.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Math.043
        math_043 = nodegroup.nodes.new("ShaderNodeMath")
        math_043.name = "Math.043"
        math_043.operation = 'SQRT'
        math_043.use_clamp = False
        #Value_001
        math_043.inputs[1].default_value = 0.5
        #Value_002
        math_043.inputs[2].default_value = 0.5

        #node Math.027
        math_027 = nodegroup.nodes.new("ShaderNodeMath")
        math_027.name = "Math.027"
        math_027.operation = 'POWER'
        math_027.use_clamp = False
        #Value_001
        math_027.inputs[1].default_value = 6.0
        #Value_002
        math_027.inputs[2].default_value = 0.5

        #node Math.031
        math_031 = nodegroup.nodes.new("ShaderNodeMath")
        math_031.name = "Math.031"
        math_031.operation = 'MULTIPLY'
        math_031.use_clamp = False
        #Value_001
        math_031.inputs[1].default_value = 0.699999988079071
        #Value_002
        math_031.inputs[2].default_value = 0.5

        #node Math.030
        math_030 = nodegroup.nodes.new("ShaderNodeMath")
        math_030.name = "Math.030"
        math_030.operation = 'SUBTRACT'
        math_030.use_clamp = False
        #Value
        math_030.inputs[0].default_value = 1.0
        #Value_002
        math_030.inputs[2].default_value = 0.5

        #node Math.032
        math_032 = nodegroup.nodes.new("ShaderNodeMath")
        math_032.name = "Math.032"
        math_032.operation = 'POWER'
        math_032.use_clamp = False
        #Value_001
        math_032.inputs[1].default_value = 6.0
        #Value_002
        math_032.inputs[2].default_value = 0.5

        #node Math.033
        math_033 = nodegroup.nodes.new("ShaderNodeMath")
        math_033.name = "Math.033"
        math_033.operation = 'SQRT'
        math_033.use_clamp = False
        #Value_001
        math_033.inputs[1].default_value = 0.5
        #Value_002
        math_033.inputs[2].default_value = 0.5

        #node Mix.003
        mix_003 = nodegroup.nodes.new("ShaderNodeMix")
        mix_003.name = "Mix.003"
        mix_003.blend_type = 'MIX'
        mix_003.clamp_factor = True
        mix_003.clamp_result = False
        mix_003.data_type = 'FLOAT'
        mix_003.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_003.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_003.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_003.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_003.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_003.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.005
        mix_005 = nodegroup.nodes.new("ShaderNodeMix")
        mix_005.name = "Mix.005"
        mix_005.blend_type = 'MIX'
        mix_005.clamp_factor = True
        mix_005.clamp_result = False
        mix_005.data_type = 'FLOAT'
        mix_005.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_005.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_005.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_005.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_005.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_005.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.010
        mix_010 = nodegroup.nodes.new("ShaderNodeMix")
        mix_010.name = "Mix.010"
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
        #A_Color
        mix_010.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_010.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.011
        mix_011 = nodegroup.nodes.new("ShaderNodeMix")
        mix_011.name = "Mix.011"
        mix_011.blend_type = 'MIX'
        mix_011.clamp_factor = True
        mix_011.clamp_result = False
        mix_011.data_type = 'FLOAT'
        mix_011.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_011.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_011.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_011.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_011.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_011.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.002
        mix_002 = nodegroup.nodes.new("ShaderNodeMix")
        mix_002.name = "Mix.002"
        mix_002.blend_type = 'MIX'
        mix_002.clamp_factor = True
        mix_002.clamp_result = False
        mix_002.data_type = 'FLOAT'
        mix_002.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_002.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_002.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_002.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_002.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_002.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.004
        mix_004 = nodegroup.nodes.new("ShaderNodeMix")
        mix_004.name = "Mix.004"
        mix_004.blend_type = 'MIX'
        mix_004.clamp_factor = True
        mix_004.clamp_result = False
        mix_004.data_type = 'FLOAT'
        mix_004.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_004.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_004.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_004.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_004.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_004.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.007
        mix_007 = nodegroup.nodes.new("ShaderNodeMix")
        mix_007.name = "Mix.007"
        mix_007.blend_type = 'MIX'
        mix_007.clamp_factor = True
        mix_007.clamp_result = False
        mix_007.data_type = 'FLOAT'
        mix_007.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_007.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_007.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_007.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_007.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_007.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.006
        mix_006 = nodegroup.nodes.new("ShaderNodeMix")
        mix_006.name = "Mix.006"
        mix_006.blend_type = 'MIX'
        mix_006.clamp_factor = True
        mix_006.clamp_result = False
        mix_006.data_type = 'FLOAT'
        mix_006.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_006.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_006.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_006.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_006.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_006.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.008
        mix_008 = nodegroup.nodes.new("ShaderNodeMix")
        mix_008.name = "Mix.008"
        mix_008.blend_type = 'MIX'
        mix_008.clamp_factor = True
        mix_008.clamp_result = False
        mix_008.data_type = 'FLOAT'
        mix_008.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_008.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_008.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_008.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_008.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_008.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.009
        mix_009 = nodegroup.nodes.new("ShaderNodeMix")
        mix_009.name = "Mix.009"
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
        #A_Color
        mix_009.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_009.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.013
        mix_013 = nodegroup.nodes.new("ShaderNodeMix")
        mix_013.name = "Mix.013"
        mix_013.blend_type = 'MIX'
        mix_013.clamp_factor = True
        mix_013.clamp_result = False
        mix_013.data_type = 'FLOAT'
        mix_013.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_013.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_013.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_013.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_013.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_013.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.012
        mix_012 = nodegroup.nodes.new("ShaderNodeMix")
        mix_012.name = "Mix.012"
        mix_012.blend_type = 'MIX'
        mix_012.clamp_factor = True
        mix_012.clamp_result = False
        mix_012.data_type = 'FLOAT'
        mix_012.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_012.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_012.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_012.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_012.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_012.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.014
        mix_014 = nodegroup.nodes.new("ShaderNodeMix")
        mix_014.name = "Mix.014"
        mix_014.blend_type = 'MIX'
        mix_014.clamp_factor = True
        mix_014.clamp_result = False
        mix_014.data_type = 'FLOAT'
        mix_014.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_014.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_014.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_014.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_014.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_014.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Math.024
        math_024 = nodegroup.nodes.new("ShaderNodeMath")
        math_024.name = "Math.024"
        math_024.operation = 'SUBTRACT'
        math_024.use_clamp = False
        #Value
        math_024.inputs[0].default_value = 1.0
        #Value_002
        math_024.inputs[2].default_value = 0.5

        #node Math.048
        math_048_1 = nodegroup.nodes.new("ShaderNodeMath")
        math_048_1.name = "Math.048"
        math_048_1.operation = 'MULTIPLY'
        math_048_1.use_clamp = False
        #Value_002
        math_048_1.inputs[2].default_value = 0.5

        #node Reroute
        reroute_2 = nodegroup.nodes.new("NodeReroute")
        reroute_2.name = "Reroute"
        #node Math.039
        math_039 = nodegroup.nodes.new("ShaderNodeMath")
        math_039.name = "Math.039"
        math_039.operation = 'SUBTRACT'
        math_039.use_clamp = False
        #Value
        math_039.inputs[0].default_value = 1.0
        #Value_002
        math_039.inputs[2].default_value = 0.5

        #node Math.049
        math_049_1 = nodegroup.nodes.new("ShaderNodeMath")
        math_049_1.name = "Math.049"
        math_049_1.operation = 'MULTIPLY'
        math_049_1.use_clamp = False
        #Value_002
        math_049_1.inputs[2].default_value = 0.5

        #node Group Input
        group_input_5 = nodegroup.nodes.new("NodeGroupInput")
        group_input_5.name = "Group Input"
        #nodegroup inputs
        #input Selector
        compat.new_group_socket(nodegroup, 'INPUT', 'NodeSocketFloat', "Selector", default_value=1.0, min_value=1.0, max_value=14.0, attribute_domain='POINT')

        #input Gloss
        compat.new_group_socket(nodegroup, 'INPUT', 'NodeSocketFloat', "Gloss", default_value=0.0, min_value=-3.402820018375656e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)



        #node Group Output
        group_output_5 = nodegroup.nodes.new("NodeGroupOutput")
        group_output_5.name = "Group Output"
        group_output_5.is_active_output = True
        #nodegroup outputs
        #output Roughness
        compat.new_group_socket(nodegroup, 'OUTPUT', 'NodeSocketFloat', "Roughness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)



        #node Reroute.012
        reroute_012 = nodegroup.nodes.new("NodeReroute")
        reroute_012.name = "Reroute.012"
        #node Reroute.011
        reroute_011 = nodegroup.nodes.new("NodeReroute")
        reroute_011.name = "Reroute.011"
        #node Reroute.016
        reroute_016 = nodegroup.nodes.new("NodeReroute")
        reroute_016.name = "Reroute.016"
        #node Reroute.018
        reroute_018 = nodegroup.nodes.new("NodeReroute")
        reroute_018.name = "Reroute.018"
        #node Reroute.017
        reroute_017 = nodegroup.nodes.new("NodeReroute")
        reroute_017.name = "Reroute.017"
        #node Reroute.009
        reroute_009 = nodegroup.nodes.new("NodeReroute")
        reroute_009.name = "Reroute.009"
        #node Reroute.008
        reroute_008 = nodegroup.nodes.new("NodeReroute")
        reroute_008.name = "Reroute.008"
        #node Reroute.010
        reroute_010 = nodegroup.nodes.new("NodeReroute")
        reroute_010.name = "Reroute.010"
        #node Reroute.006
        reroute_006 = nodegroup.nodes.new("NodeReroute")
        reroute_006.name = "Reroute.006"
        #node Reroute.007
        reroute_007 = nodegroup.nodes.new("NodeReroute")
        reroute_007.name = "Reroute.007"
        #node Reroute.005
        reroute_005 = nodegroup.nodes.new("NodeReroute")
        reroute_005.name = "Reroute.005"
        #node Reroute.014
        reroute_014 = nodegroup.nodes.new("NodeReroute")
        reroute_014.name = "Reroute.014"
        #node Reroute.013
        reroute_013 = nodegroup.nodes.new("NodeReroute")
        reroute_013.name = "Reroute.013"
        #node Reroute.015
        reroute_015 = nodegroup.nodes.new("NodeReroute")
        reroute_015.name = "Reroute.015"
        #node Map Range
        map_range_1 = nodegroup.nodes.new("ShaderNodeMapRange")
        map_range_1.name = "Map Range"
        map_range_1.clamp = False
        map_range_1.data_type = 'FLOAT'
        map_range_1.interpolation_type = 'LINEAR'
        #From Min
        map_range_1.inputs[1].default_value = 1.0
        #From Max
        map_range_1.inputs[2].default_value = 14.0
        #To Min
        map_range_1.inputs[3].default_value = 0.0
        #To Max
        map_range_1.inputs[4].default_value = 13.0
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

        #node Group
        group = nodegroup.nodes.new("ShaderNodeGroup")
        group.name = "Group"
        group.node_tree = nodegroup_001

        #node Math.012
        math_012_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_012_3.name = "Math.012"
        math_012_3.operation = 'MULTIPLY'
        math_012_3.use_clamp = False
        #Value_002
        math_012_3.inputs[2].default_value = 0.5

        #node Math.013
        math_013_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_013_3.name = "Math.013"
        math_013_3.operation = 'MAXIMUM'
        math_013_3.use_clamp = False
        #Value_001
        math_013_3.inputs[1].default_value = 0.0078119998797774315
        #Value_002
        math_013_3.inputs[2].default_value = 0.5

        #node Math.019
        math_019_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_019_3.name = "Math.019"
        math_019_3.operation = 'SUBTRACT'
        math_019_3.use_clamp = False
        #Value
        math_019_3.inputs[0].default_value = 1.0
        #Value_002
        math_019_3.inputs[2].default_value = 0.5

        #node Math.021
        math_021_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_021_3.name = "Math.021"
        math_021_3.operation = 'MAXIMUM'
        math_021_3.use_clamp = False
        #Value_001
        math_021_3.inputs[1].default_value = 0.0078119998797774315
        #Value_002
        math_021_3.inputs[2].default_value = 0.5

        #node Math.015
        math_015_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_015_3.name = "Math.015"
        math_015_3.operation = 'SQRT'
        math_015_3.use_clamp = False
        #Value_001
        math_015_3.inputs[1].default_value = 0.5
        #Value_002
        math_015_3.inputs[2].default_value = 0.5

        #node Math.018
        math_018_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_018_3.name = "Math.018"
        math_018_3.operation = 'SUBTRACT'
        math_018_3.use_clamp = False
        #Value
        math_018_3.inputs[0].default_value = 1.0
        #Value_002
        math_018_3.inputs[2].default_value = 0.5

        #node Math.016
        math_016_3 = nodegroup.nodes.new("ShaderNodeMath")
        math_016_3.name = "Math.016"
        math_016_3.operation = 'MAXIMUM'
        math_016_3.use_clamp = False
        #Value_001
        math_016_3.inputs[1].default_value = 0.0078125
        #Value_002
        math_016_3.inputs[2].default_value = 0.5

        #Set parents
        math_029.parent = frame_009
        math_026.parent = frame_009
        math_022_3.parent = frame_007
        math_023_3.parent = frame_007
        math_014_3.parent = frame_003
        math_011_3.parent = frame_003
        math_008_3.parent = frame_002
        math_009_3.parent = frame_002
        math_004_3.parent = frame_001
        math_005_3.parent = frame_001
        math_007_3.parent = frame_001
        math_001.parent = frame
        math_002_3.parent = frame
        math_003_3.parent = frame
        math.parent = frame
        math_006_3.parent = frame_001
        math_010_3.parent = frame_002
        math_017_3.parent = frame_006
        math_020_3.parent = frame_006
        math_034.parent = frame_011
        math_035.parent = frame_011
        math_041.parent = frame_011
        math_028.parent = frame_007
        math_037.parent = frame_012
        math_036.parent = frame_012
        math_038.parent = frame_012
        math_042.parent = frame_012
        math_025.parent = frame_008_1
        math_045.parent = frame_008_1
        reroute_001_2.parent = frame_008_1
        reroute_002_3.parent = frame_008_1
        math_044.parent = frame_008_1
        mix.parent = frame_008_1
        math_040.parent = frame_013
        math_046.parent = frame_013
        reroute_004.parent = frame_013
        reroute_003_2.parent = frame_013
        math_047.parent = frame_013
        mix_001.parent = frame_013
        math_043.parent = frame_013
        math_027.parent = frame_009
        math_031.parent = frame_010
        math_030.parent = frame_010
        math_032.parent = frame_010
        math_033.parent = frame_010
        math_024.parent = frame_008_1
        math_048_1.parent = frame_008_1
        math_039.parent = frame_013
        math_049_1.parent = frame_013
        math_012_3.parent = frame_003
        math_013_3.parent = frame_003
        math_019_3.parent = frame_005
        math_021_3.parent = frame_005
        math_015_3.parent = frame_004
        math_018_3.parent = frame_004
        math_016_3.parent = frame_004

        #Set locations
        frame_009.location = (-3.0, -2669.0)
        frame_007.location = (-8.0, -475.0)
        frame_003.location = (0.0, -240.0)
        frame_002.location = (-10.0, 20.0)
        frame_001.location = (-9.0, 175.0)
        frame.location = (-9.0, 435.0)
        frame_006.location = (-8.0, 5.0)
        frame_011.location = (-8.0, -235.0)
        frame_012.location = (-8.0, -700.0)
        frame_008_1.location = (12.0, -1019.0)
        frame_013.location = (-43.0, -1320.0)
        frame_010.location = (-13.0, -2909.0)
        frame_005.location = (-10.0, -500.0)
        frame_004.location = (0.0, -760.0)
        math_029.location = (-387.0, 469.0)
        math_026.location = (-207.0, 469.0)
        math_022_3.location = (-382.0, -645.0)
        math_023_3.location = (-206.54116821289062, -647.250732421875)
        math_014_3.location = (-10.0, 360.0)
        math_011_3.location = (-390.0, 360.0)
        math_008_3.location = (-380.0, 360.0)
        math_009_3.location = (-180.0, 360.0)
        math_004_3.location = (-206.64356994628906, 465.12322998046875)
        math_005_3.location = (-33.98015594482422, 455.095703125)
        math_007_3.location = (-380.9010925292969, 454.980224609375)
        math_001.location = (-206.64356994628906, 465.12322998046875)
        math_002_3.location = (-33.98015594482422, 455.095703125)
        math_003_3.location = (139.93447875976562, 447.5750732421875)
        math.location = (-380.9010925292969, 454.980224609375)
        math_006_3.location = (139.93447875976562, 447.5750732421875)
        math_010_3.location = (10.0, 360.0)
        math_017_3.location = (-382.0, -645.0)
        math_020_3.location = (-162.0, -645.0)
        math_034.location = (-382.0, -645.0)
        math_035.location = (-162.0, -645.0)
        math_041.location = (24.85565185546875, -669.9462890625)
        math_028.location = (-26.541168212890625, -647.250732421875)
        math_037.location = (-202.0, -660.0)
        math_036.location = (-382.0, -660.0)
        math_038.location = (-22.0, -660.0)
        math_042.location = (138.0, -660.0)
        math_025.location = (-222.0, -629.0)
        math_045.location = (-42.0, -629.0)
        reroute_001_2.location = (-42.0, -609.0)
        reroute_002_3.location = (118.0, -609.0)
        math_044.location = (158.0, -629.0)
        mix.location = (338.0, -629.0)
        math_040.location = (-167.0, -628.0)
        math_046.location = (-7.0, -628.0)
        reroute_004.location = (-7.0, -608.0)
        reroute_003_2.location = (153.0, -608.0)
        math_047.location = (193.0, -628.0)
        mix_001.location = (373.0, -628.0)
        math_043.location = (553.0, -628.0)
        math_027.location = (-27.0, 469.0)
        math_031.location = (-377.0, 469.0)
        math_030.location = (-197.0, 469.0)
        math_032.location = (-17.0, 469.0)
        math_033.location = (163.0, 469.0)
        mix_003.location = (1960.0, 1080.0)
        mix_005.location = (2520.0, 680.0)
        mix_010.location = (2880.0, 420.0)
        mix_011.location = (3620.0, -100.0)
        mix_002.location = (1776.0675048828125, 1225.52001953125)
        mix_004.location = (2140.0, 940.0)
        mix_007.location = (2340.0, 820.0)
        mix_006.location = (2700.0, 540.0)
        mix_008.location = (3060.0, 280.0)
        mix_009.location = (3240.0, 140.0)
        mix_013.location = (3440.0, 20.0)
        mix_012.location = (3800.0, -240.0)
        mix_014.location = (3980.0, -340.0)
        math_024.location = (-412.0, -621.0)
        math_048_1.location = (-592.0, -621.0)
        reroute_2.location = (-1660.0, -1760.0)
        math_039.location = (-357.0, -620.0)
        math_049_1.location = (-537.0, -620.0)
        group_input_5.location = (-2280.0, -940.0)
        group_output_5.location = (4640.607421875, 277.9932556152344)
        reroute_012.location = (907.3662109375, -634.732666015625)
        reroute_011.location = (907.3662109375, -674.732666015625)
        reroute_016.location = (907.3662109375, -714.732666015625)
        reroute_018.location = (719.2772827148438, 1037.1004638671875)
        reroute_017.location = (719.2772827148438, 977.7977294921875)
        reroute_009.location = (2172.573486328125, -1522.1517333984375)
        reroute_008.location = (2172.573486328125, -1562.1517333984375)
        reroute_010.location = (2172.573486328125, -1602.1517333984375)
        reroute_006.location = (2182.156494140625, -1769.50390625)
        reroute_007.location = (2182.156494140625, -1729.50390625)
        reroute_005.location = (2182.156494140625, -1809.50390625)
        reroute_014.location = (922.0013427734375, -464.64141845703125)
        reroute_013.location = (922.0013427734375, -504.64141845703125)
        reroute_015.location = (922.0013427734375, -544.6414184570312)
        map_range_1.location = (-1620.8477783203125, -951.176513671875)
        group.location = (1434.4483642578125, -817.4617309570312)
        math_012_3.location = (-190.0, 360.0)
        math_013_3.location = (170.0, 360.0)
        math_019_3.location = (-380.0, 360.0)
        math_021_3.location = (-79.46914672851562, 351.0947265625)
        math_015_3.location = (-10.0, 360.0)
        math_018_3.location = (-390.0, 360.0)
        math_016_3.location = (170.0, 360.0)

        #Set dimensions
        frame_009.width, frame_009.height = 560.0, 224.0
        frame_007.width, frame_007.height = 555.0, 226.0
        frame_003.width, frame_003.height = 760.0, 224.0
        frame_002.width, frame_002.height = 590.0, 224.0
        frame_001.width, frame_001.height = 721.0, 234.0
        frame.width, frame.height = 721.0, 234.0
        frame_006.width, frame_006.height = 420.0, 224.0
        frame_011.width, frame_011.height = 607.0, 227.0
        frame_012.width, frame_012.height = 720.0, 224.0
        frame_008_1.width, frame_008_1.height = 1130.0, 276.0
        frame_013.width, frame_013.height = 1290.0, 276.0
        frame_010.width, frame_010.height = 740.0, 224.0
        frame_005.width, frame_005.height = 501.0, 233.0
        frame_004.width, frame_004.height = 760.0, 224.0
        math_029.width, math_029.height = 140.0, 100.0
        math_026.width, math_026.height = 140.0, 100.0
        math_022_3.width, math_022_3.height = 140.0, 100.0
        math_023_3.width, math_023_3.height = 140.0, 100.0
        math_014_3.width, math_014_3.height = 140.0, 100.0
        math_011_3.width, math_011_3.height = 140.0, 100.0
        math_008_3.width, math_008_3.height = 140.0, 100.0
        math_009_3.width, math_009_3.height = 140.0, 100.0
        math_004_3.width, math_004_3.height = 140.0, 100.0
        math_005_3.width, math_005_3.height = 140.0, 100.0
        math_007_3.width, math_007_3.height = 140.0, 100.0
        math_001.width, math_001.height = 140.0, 100.0
        math_002_3.width, math_002_3.height = 140.0, 100.0
        math_003_3.width, math_003_3.height = 140.0, 100.0
        math.width, math.height = 140.0, 100.0
        math_006_3.width, math_006_3.height = 140.0, 100.0
        math_010_3.width, math_010_3.height = 140.0, 100.0
        math_017_3.width, math_017_3.height = 140.0, 100.0
        math_020_3.width, math_020_3.height = 140.0, 100.0
        math_034.width, math_034.height = 140.0, 100.0
        math_035.width, math_035.height = 140.0, 100.0
        math_041.width, math_041.height = 140.0, 100.0
        math_028.width, math_028.height = 140.0, 100.0
        math_037.width, math_037.height = 140.0, 100.0
        math_036.width, math_036.height = 140.0, 100.0
        math_038.width, math_038.height = 140.0, 100.0
        math_042.width, math_042.height = 140.0, 100.0
        math_025.width, math_025.height = 140.0, 100.0
        math_045.width, math_045.height = 140.0, 100.0
        reroute_001_2.width, reroute_001_2.height = 16.0, 100.0
        reroute_002_3.width, reroute_002_3.height = 16.0, 100.0
        math_044.width, math_044.height = 140.0, 100.0
        mix.width, mix.height = 140.0, 100.0
        math_040.width, math_040.height = 140.0, 100.0
        math_046.width, math_046.height = 140.0, 100.0
        reroute_004.width, reroute_004.height = 16.0, 100.0
        reroute_003_2.width, reroute_003_2.height = 16.0, 100.0
        math_047.width, math_047.height = 140.0, 100.0
        mix_001.width, mix_001.height = 140.0, 100.0
        math_043.width, math_043.height = 140.0, 100.0
        math_027.width, math_027.height = 140.0, 100.0
        math_031.width, math_031.height = 140.0, 100.0
        math_030.width, math_030.height = 140.0, 100.0
        math_032.width, math_032.height = 140.0, 100.0
        math_033.width, math_033.height = 140.0, 100.0
        mix_003.width, mix_003.height = 140.0, 100.0
        mix_005.width, mix_005.height = 140.0, 100.0
        mix_010.width, mix_010.height = 140.0, 100.0
        mix_011.width, mix_011.height = 140.0, 100.0
        mix_002.width, mix_002.height = 140.0, 100.0
        mix_004.width, mix_004.height = 140.0, 100.0
        mix_007.width, mix_007.height = 140.0, 100.0
        mix_006.width, mix_006.height = 140.0, 100.0
        mix_008.width, mix_008.height = 140.0, 100.0
        mix_009.width, mix_009.height = 140.0, 100.0
        mix_013.width, mix_013.height = 140.0, 100.0
        mix_012.width, mix_012.height = 140.0, 100.0
        mix_014.width, mix_014.height = 140.0, 100.0
        math_024.width, math_024.height = 140.0, 100.0
        math_048_1.width, math_048_1.height = 140.0, 100.0
        reroute_2.width, reroute_2.height = 16.0, 100.0
        math_039.width, math_039.height = 140.0, 100.0
        math_049_1.width, math_049_1.height = 140.0, 100.0
        group_input_5.width, group_input_5.height = 140.0, 100.0
        group_output_5.width, group_output_5.height = 140.0, 100.0
        reroute_012.width, reroute_012.height = 16.0, 100.0
        reroute_011.width, reroute_011.height = 16.0, 100.0
        reroute_016.width, reroute_016.height = 16.0, 100.0
        reroute_018.width, reroute_018.height = 16.0, 100.0
        reroute_017.width, reroute_017.height = 16.0, 100.0
        reroute_009.width, reroute_009.height = 16.0, 100.0
        reroute_008.width, reroute_008.height = 16.0, 100.0
        reroute_010.width, reroute_010.height = 16.0, 100.0
        reroute_006.width, reroute_006.height = 16.0, 100.0
        reroute_007.width, reroute_007.height = 16.0, 100.0
        reroute_005.width, reroute_005.height = 16.0, 100.0
        reroute_014.width, reroute_014.height = 16.0, 100.0
        reroute_013.width, reroute_013.height = 16.0, 100.0
        reroute_015.width, reroute_015.height = 16.0, 100.0
        map_range_1.width, map_range_1.height = 140.0, 100.0
        group.width, group.height = 140.0, 100.0
        math_012_3.width, math_012_3.height = 140.0, 100.0
        math_013_3.width, math_013_3.height = 140.0, 100.0
        math_019_3.width, math_019_3.height = 140.0, 100.0
        math_021_3.width, math_021_3.height = 140.0, 100.0
        math_015_3.width, math_015_3.height = 140.0, 100.0
        math_018_3.width, math_018_3.height = 140.0, 100.0
        math_016_3.width, math_016_3.height = 140.0, 100.0

        #initialize nodegroup links
        #math_002_3.Value -> math_003_3.Value
        nodegroup.links.new(math_002_3.outputs[0], math_003_3.inputs[0])
        #math.Value -> math_001.Value
        nodegroup.links.new(math.outputs[0], math_001.inputs[1])
        #math_001.Value -> math_002_3.Value
        nodegroup.links.new(math_001.outputs[0], math_002_3.inputs[1])
        #group_input_5.Gloss -> math.Value
        nodegroup.links.new(group_input_5.outputs[1], math.inputs[1])
        #math_005_3.Value -> math_006_3.Value
        nodegroup.links.new(math_005_3.outputs[0], math_006_3.inputs[0])
        #math_007_3.Value -> math_004_3.Value
        nodegroup.links.new(math_007_3.outputs[0], math_004_3.inputs[1])
        #math_004_3.Value -> math_005_3.Value
        nodegroup.links.new(math_004_3.outputs[0], math_005_3.inputs[1])
        #group_input_5.Gloss -> math_007_3.Value
        nodegroup.links.new(group_input_5.outputs[1], math_007_3.inputs[1])
        #group_input_5.Gloss -> math_008_3.Value
        nodegroup.links.new(group_input_5.outputs[1], math_008_3.inputs[1])
        #math_008_3.Value -> math_009_3.Value
        nodegroup.links.new(math_008_3.outputs[0], math_009_3.inputs[0])
        #math_008_3.Value -> math_009_3.Value
        nodegroup.links.new(math_008_3.outputs[0], math_009_3.inputs[1])
        #math_009_3.Value -> math_010_3.Value
        nodegroup.links.new(math_009_3.outputs[0], math_010_3.inputs[0])
        #math_011_3.Value -> math_012_3.Value
        nodegroup.links.new(math_011_3.outputs[0], math_012_3.inputs[0])
        #math_011_3.Value -> math_012_3.Value
        nodegroup.links.new(math_011_3.outputs[0], math_012_3.inputs[1])
        #group_input_5.Gloss -> math_011_3.Value
        nodegroup.links.new(group_input_5.outputs[1], math_011_3.inputs[1])
        #math_012_3.Value -> math_014_3.Value
        nodegroup.links.new(math_012_3.outputs[0], math_014_3.inputs[0])
        #math_014_3.Value -> math_013_3.Value
        nodegroup.links.new(math_014_3.outputs[0], math_013_3.inputs[0])
        #math_015_3.Value -> math_016_3.Value
        nodegroup.links.new(math_015_3.outputs[0], math_016_3.inputs[0])
        #group_input_5.Gloss -> math_019_3.Value
        nodegroup.links.new(group_input_5.outputs[1], math_019_3.inputs[1])
        #group_input_5.Gloss -> math_018_3.Value
        nodegroup.links.new(group_input_5.outputs[1], math_018_3.inputs[1])
        #math_019_3.Value -> math_021_3.Value
        nodegroup.links.new(math_019_3.outputs[0], math_021_3.inputs[0])
        #math_018_3.Value -> math_015_3.Value
        nodegroup.links.new(math_018_3.outputs[0], math_015_3.inputs[0])
        #math_017_3.Value -> math_020_3.Value
        nodegroup.links.new(math_017_3.outputs[0], math_020_3.inputs[0])
        #reroute_2.Output -> math_017_3.Value
        nodegroup.links.new(reroute_2.outputs[0], math_017_3.inputs[1])
        #math_029.Value -> math_026.Value
        nodegroup.links.new(math_029.outputs[0], math_026.inputs[1])
        #math_026.Value -> math_027.Value
        nodegroup.links.new(math_026.outputs[0], math_027.inputs[0])
        #math_032.Value -> math_033.Value
        nodegroup.links.new(math_032.outputs[0], math_033.inputs[0])
        #math_031.Value -> math_030.Value
        nodegroup.links.new(math_031.outputs[0], math_030.inputs[1])
        #math_030.Value -> math_032.Value
        nodegroup.links.new(math_030.outputs[0], math_032.inputs[0])
        #group_input_5.Gloss -> reroute_2.Input
        nodegroup.links.new(group_input_5.outputs[1], reroute_2.inputs[0])
        #reroute_2.Output -> math_022_3.Value
        nodegroup.links.new(reroute_2.outputs[0], math_022_3.inputs[1])
        #math_022_3.Value -> math_023_3.Value
        nodegroup.links.new(math_022_3.outputs[0], math_023_3.inputs[1])
        #math_023_3.Value -> math_028.Value
        nodegroup.links.new(math_023_3.outputs[0], math_028.inputs[1])
        #math_048_1.Value -> math_024.Value
        nodegroup.links.new(math_048_1.outputs[0], math_024.inputs[1])
        #reroute_2.Output -> math_029.Value
        nodegroup.links.new(reroute_2.outputs[0], math_029.inputs[0])
        #reroute_2.Output -> math_031.Value
        nodegroup.links.new(reroute_2.outputs[0], math_031.inputs[0])
        #math_034.Value -> math_035.Value
        nodegroup.links.new(math_034.outputs[0], math_035.inputs[0])
        #math_036.Value -> math_037.Value
        nodegroup.links.new(math_036.outputs[0], math_037.inputs[1])
        #math_037.Value -> math_038.Value
        nodegroup.links.new(math_037.outputs[0], math_038.inputs[1])
        #math_039.Value -> math_040.Value
        nodegroup.links.new(math_039.outputs[0], math_040.inputs[1])
        #mix_001.Result -> math_043.Value
        nodegroup.links.new(mix_001.outputs[0], math_043.inputs[0])
        #math_038.Value -> math_042.Value
        nodegroup.links.new(math_038.outputs[0], math_042.inputs[0])
        #math_035.Value -> math_041.Value
        nodegroup.links.new(math_035.outputs[0], math_041.inputs[0])
        #math_049_1.Value -> math_039.Value
        nodegroup.links.new(math_049_1.outputs[0], math_039.inputs[1])
        #reroute_2.Output -> math_036.Value
        nodegroup.links.new(reroute_2.outputs[0], math_036.inputs[1])
        #reroute_2.Output -> math_034.Value
        nodegroup.links.new(reroute_2.outputs[0], math_034.inputs[1])
        #math_024.Value -> math_025.Value
        nodegroup.links.new(math_024.outputs[0], math_025.inputs[1])
        #reroute_002_3.Output -> math_044.Value
        nodegroup.links.new(reroute_002_3.outputs[0], math_044.inputs[0])
        #math_025.Value -> math_045.Value
        nodegroup.links.new(math_025.outputs[0], math_045.inputs[0])
        #math_025.Value -> math_045.Value
        nodegroup.links.new(math_025.outputs[0], math_045.inputs[1])
        #math_045.Value -> math_044.Value
        nodegroup.links.new(math_045.outputs[0], math_044.inputs[1])
        #math_044.Value -> mix.Factor
        nodegroup.links.new(math_044.outputs[0], mix.inputs[0])
        #math_025.Value -> reroute_001_2.Input
        nodegroup.links.new(math_025.outputs[0], reroute_001_2.inputs[0])
        #reroute_001_2.Output -> reroute_002_3.Input
        nodegroup.links.new(reroute_001_2.outputs[0], reroute_002_3.inputs[0])
        #reroute_003_2.Output -> math_047.Value
        nodegroup.links.new(reroute_003_2.outputs[0], math_047.inputs[0])
        #math_046.Value -> math_047.Value
        nodegroup.links.new(math_046.outputs[0], math_047.inputs[1])
        #reroute_004.Output -> reroute_003_2.Input
        nodegroup.links.new(reroute_004.outputs[0], reroute_003_2.inputs[0])
        #math_040.Value -> math_046.Value
        nodegroup.links.new(math_040.outputs[0], math_046.inputs[1])
        #math_040.Value -> math_046.Value
        nodegroup.links.new(math_040.outputs[0], math_046.inputs[0])
        #math_040.Value -> reroute_004.Input
        nodegroup.links.new(math_040.outputs[0], reroute_004.inputs[0])
        #math_047.Value -> mix_001.Factor
        nodegroup.links.new(math_047.outputs[0], mix_001.inputs[0])
        #math_003_3.Value -> reroute_018.Input
        nodegroup.links.new(math_003_3.outputs[0], reroute_018.inputs[0])
        #math_006_3.Value -> reroute_017.Input
        nodegroup.links.new(math_006_3.outputs[0], reroute_017.inputs[0])
        #math_010_3.Value -> reroute_014.Input
        nodegroup.links.new(math_010_3.outputs[0], reroute_014.inputs[0])
        #math_013_3.Value -> reroute_013.Input
        nodegroup.links.new(math_013_3.outputs[0], reroute_013.inputs[0])
        #math_021_3.Value -> reroute_015.Input
        nodegroup.links.new(math_021_3.outputs[0], reroute_015.inputs[0])
        #math_016_3.Value -> reroute_012.Input
        nodegroup.links.new(math_016_3.outputs[0], reroute_012.inputs[0])
        #math_020_3.Value -> reroute_011.Input
        nodegroup.links.new(math_020_3.outputs[0], reroute_011.inputs[0])
        #math_041.Value -> reroute_016.Input
        nodegroup.links.new(math_041.outputs[0], reroute_016.inputs[0])
        #math_028.Value -> reroute_009.Input
        nodegroup.links.new(math_028.outputs[0], reroute_009.inputs[0])
        #math_042.Value -> reroute_008.Input
        nodegroup.links.new(math_042.outputs[0], reroute_008.inputs[0])
        #mix.Result -> reroute_010.Input
        nodegroup.links.new(mix.outputs[0], reroute_010.inputs[0])
        #math_043.Value -> reroute_007.Input
        nodegroup.links.new(math_043.outputs[0], reroute_007.inputs[0])
        #math_027.Value -> reroute_006.Input
        nodegroup.links.new(math_027.outputs[0], reroute_006.inputs[0])
        #math_033.Value -> reroute_005.Input
        nodegroup.links.new(math_033.outputs[0], reroute_005.inputs[0])
        #reroute_018.Output -> mix_002.A
        nodegroup.links.new(reroute_018.outputs[0], mix_002.inputs[2])
        #reroute_017.Output -> mix_002.B
        nodegroup.links.new(reroute_017.outputs[0], mix_002.inputs[3])
        #reroute_014.Output -> mix_003.B
        nodegroup.links.new(reroute_014.outputs[0], mix_003.inputs[3])
        #reroute_013.Output -> mix_004.B
        nodegroup.links.new(reroute_013.outputs[0], mix_004.inputs[3])
        #reroute_015.Output -> mix_007.B
        nodegroup.links.new(reroute_015.outputs[0], mix_007.inputs[3])
        #reroute_012.Output -> mix_005.B
        nodegroup.links.new(reroute_012.outputs[0], mix_005.inputs[3])
        #reroute_011.Output -> mix_006.B
        nodegroup.links.new(reroute_011.outputs[0], mix_006.inputs[3])
        #reroute_016.Output -> mix_010.B
        nodegroup.links.new(reroute_016.outputs[0], mix_010.inputs[3])
        #reroute_009.Output -> mix_008.B
        nodegroup.links.new(reroute_009.outputs[0], mix_008.inputs[3])
        #reroute_008.Output -> mix_009.B
        nodegroup.links.new(reroute_008.outputs[0], mix_009.inputs[3])
        #reroute_010.Output -> mix_013.B
        nodegroup.links.new(reroute_010.outputs[0], mix_013.inputs[3])
        #reroute_007.Output -> mix_011.B
        nodegroup.links.new(reroute_007.outputs[0], mix_011.inputs[3])
        #reroute_006.Output -> mix_012.B
        nodegroup.links.new(reroute_006.outputs[0], mix_012.inputs[3])
        #reroute_005.Output -> mix_014.B
        nodegroup.links.new(reroute_005.outputs[0], mix_014.inputs[3])
        #mix_002.Result -> mix_003.A
        nodegroup.links.new(mix_002.outputs[0], mix_003.inputs[2])
        #mix_003.Result -> mix_004.A
        nodegroup.links.new(mix_003.outputs[0], mix_004.inputs[2])
        #mix_004.Result -> mix_007.A
        nodegroup.links.new(mix_004.outputs[0], mix_007.inputs[2])
        #mix_007.Result -> mix_005.A
        nodegroup.links.new(mix_007.outputs[0], mix_005.inputs[2])
        #mix_005.Result -> mix_006.A
        nodegroup.links.new(mix_005.outputs[0], mix_006.inputs[2])
        #mix_006.Result -> mix_010.A
        nodegroup.links.new(mix_006.outputs[0], mix_010.inputs[2])
        #mix_010.Result -> mix_008.A
        nodegroup.links.new(mix_010.outputs[0], mix_008.inputs[2])
        #mix_008.Result -> mix_009.A
        nodegroup.links.new(mix_008.outputs[0], mix_009.inputs[2])
        #mix_009.Result -> mix_013.A
        nodegroup.links.new(mix_009.outputs[0], mix_013.inputs[2])
        #mix_013.Result -> mix_011.A
        nodegroup.links.new(mix_013.outputs[0], mix_011.inputs[2])
        #mix_011.Result -> mix_012.A
        nodegroup.links.new(mix_011.outputs[0], mix_012.inputs[2])
        #mix_012.Result -> mix_014.A
        nodegroup.links.new(mix_012.outputs[0], mix_014.inputs[2])
        #group.1 -> mix_002.Factor
        nodegroup.links.new(group.outputs[0], mix_002.inputs[0])
        #mix_014.Result -> group_output_5.Roughness
        nodegroup.links.new(mix_014.outputs[0], group_output_5.inputs[0])
        #group.2 -> mix_003.Factor
        nodegroup.links.new(group.outputs[1], mix_003.inputs[0])
        #group.3 -> mix_004.Factor
        nodegroup.links.new(group.outputs[2], mix_004.inputs[0])
        #group.4 -> mix_007.Factor
        nodegroup.links.new(group.outputs[3], mix_007.inputs[0])
        #group.5 -> mix_005.Factor
        nodegroup.links.new(group.outputs[4], mix_005.inputs[0])
        #group.6 -> mix_006.Factor
        nodegroup.links.new(group.outputs[5], mix_006.inputs[0])
        #group.7 -> mix_010.Factor
        nodegroup.links.new(group.outputs[6], mix_010.inputs[0])
        #group.8 -> mix_008.Factor
        nodegroup.links.new(group.outputs[7], mix_008.inputs[0])
        #group.9 -> mix_009.Factor
        nodegroup.links.new(group.outputs[8], mix_009.inputs[0])
        #group.10 -> mix_013.Factor
        nodegroup.links.new(group.outputs[9], mix_013.inputs[0])
        #group.11 -> mix_011.Factor
        nodegroup.links.new(group.outputs[10], mix_011.inputs[0])
        #group.12 -> mix_012.Factor
        nodegroup.links.new(group.outputs[11], mix_012.inputs[0])
        #group.13 -> mix_014.Factor
        nodegroup.links.new(group.outputs[12], mix_014.inputs[0])
        #map_range_1.Result -> group.Value
        nodegroup.links.new(map_range_1.outputs[0], group.inputs[0])
        #reroute_2.Output -> math_048_1.Value
        nodegroup.links.new(reroute_2.outputs[0], math_048_1.inputs[0])
        #reroute_2.Output -> math_048_1.Value
        nodegroup.links.new(reroute_2.outputs[0], math_048_1.inputs[1])
        #reroute_2.Output -> math_049_1.Value
        nodegroup.links.new(reroute_2.outputs[0], math_049_1.inputs[0])
        #reroute_2.Output -> math_049_1.Value
        nodegroup.links.new(reroute_2.outputs[0], math_049_1.inputs[1])
        #group_input_5.Selector -> map_range_1.Value
        nodegroup.links.new(group_input_5.outputs[0], map_range_1.inputs[0])
        return nodegroup

    nodegroup = nodegroup_node_group()

    #initialize NodeGroup.003 node group
    def nodegroup_003_node_group():

        existing = bpy.data.node_groups.get("NodeGroup.003")
        if existing is not None:
            return existing
        nodegroup_003 = bpy.data.node_groups.new(type='ShaderNodeTree', name="NodeGroup.003")

        #initialize nodegroup_003 nodes
        #node Frame.009
        frame_009_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_009_1.label = "Crytek Ryse Remapping"
        frame_009_1.name = "Frame.009"
        frame_009_1.label_size = 20
        frame_009_1.shrink = True

        #node Frame.007
        frame_007_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_007_1.label = "X-Ray Remapping (Hozar 2002 NET Online)"
        frame_007_1.name = "Frame.007"
        frame_007_1.label_size = 20
        frame_007_1.shrink = True

        #node Frame.003
        frame_003_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_003_1.label = "Smoothness To Roughness (Square Rooted)"
        frame_003_1.name = "Frame.003"
        frame_003_1.label_size = 20
        frame_003_1.shrink = True

        #node Frame.002
        frame_002_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_002_1.label = "Smoothness To Roughness"
        frame_002_1.name = "Frame.002"
        frame_002_1.label_size = 20
        frame_002_1.shrink = True

        #node Frame.001
        frame_001_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_001_1.label = "CoD AW"
        frame_001_1.name = "Frame.001"
        frame_001_1.label_size = 20
        frame_001_1.shrink = True

        #node Frame
        frame_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_1.label = "CoD WWII"
        frame_1.name = "Frame"
        frame_1.label_size = 20
        frame_1.shrink = True

        #node Frame.006
        frame_006_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_006_1.label = "X-Ray PBR Remapping (Xerxes1138)"
        frame_006_1.name = "Frame.006"
        frame_006_1.label_size = 20
        frame_006_1.shrink = True

        #node Frame.011
        frame_011_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_011_1.label = "X-Ray PBR Remapping (Xerxes1138) (Square Rooted)"
        frame_011_1.name = "Frame.011"
        frame_011_1.label_size = 20
        frame_011_1.shrink = True

        #node Frame.012
        frame_012_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_012_1.label = "X-Ray Remapping (Hozar 2002 NET Online) (Square Rooted)"
        frame_012_1.name = "Frame.012"
        frame_012_1.label_size = 20
        frame_012_1.shrink = True

        #node Frame.008
        frame_008_2 = nodegroup_003.nodes.new("NodeFrame")
        frame_008_2.label = "X-Ray Remapping (Hozar 2002 IX-Ray)"
        frame_008_2.name = "Frame.008"
        frame_008_2.label_size = 20
        frame_008_2.shrink = True

        #node Frame.013
        frame_013_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_013_1.label = "X-Ray Remapping (Hozar 2002 IX-Ray) (Square Rooted)"
        frame_013_1.name = "Frame.013"
        frame_013_1.label_size = 20
        frame_013_1.shrink = True

        #node Frame.010
        frame_010_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_010_1.label = "Crytek Ryse Remapping (Square Rooted)"
        frame_010_1.name = "Frame.010"
        frame_010_1.label_size = 20
        frame_010_1.shrink = True

        #node Frame.005
        frame_005_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_005_1.label = "Perceptual Smoothness To Perceptual Roughness"
        frame_005_1.name = "Frame.005"
        frame_005_1.label_size = 20
        frame_005_1.shrink = True

        #node Frame.004
        frame_004_1 = nodegroup_003.nodes.new("NodeFrame")
        frame_004_1.label = "Perceptual Smoothness To Perceptual Roughness (Square Rooted)"
        frame_004_1.name = "Frame.004"
        frame_004_1.label_size = 20
        frame_004_1.shrink = True

        #node Math.029
        math_029_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_029_1.name = "Math.029"
        math_029_1.operation = 'MULTIPLY'
        math_029_1.use_clamp = False
        #Value_001
        math_029_1.inputs[1].default_value = 0.699999988079071
        #Value_002
        math_029_1.inputs[2].default_value = 0.5

        #node Math.026
        math_026_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_026_1.name = "Math.026"
        math_026_1.operation = 'SUBTRACT'
        math_026_1.use_clamp = False
        #Value
        math_026_1.inputs[0].default_value = 1.0
        #Value_002
        math_026_1.inputs[2].default_value = 0.5

        #node Math.022
        math_022_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_022_4.name = "Math.022"
        math_022_4.operation = 'SUBTRACT'
        math_022_4.use_clamp = False
        #Value
        math_022_4.inputs[0].default_value = 1.0
        #Value_002
        math_022_4.inputs[2].default_value = 0.5

        #node Math.023
        math_023_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_023_4.name = "Math.023"
        math_023_4.operation = 'MAXIMUM'
        math_023_4.use_clamp = False
        #Value
        math_023_4.inputs[0].default_value = 0.0
        #Value_002
        math_023_4.inputs[2].default_value = 0.5

        #node Math.014
        math_014_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_014_4.name = "Math.014"
        math_014_4.operation = 'SQRT'
        math_014_4.use_clamp = False
        #Value_001
        math_014_4.inputs[1].default_value = 0.5
        #Value_002
        math_014_4.inputs[2].default_value = 0.5

        #node Math.011
        math_011_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_011_4.name = "Math.011"
        math_011_4.operation = 'SUBTRACT'
        math_011_4.use_clamp = False
        #Value
        math_011_4.inputs[0].default_value = 1.0
        #Value_002
        math_011_4.inputs[2].default_value = 0.5

        #node Math.008
        math_008_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_008_4.name = "Math.008"
        math_008_4.operation = 'SUBTRACT'
        math_008_4.use_clamp = False
        #Value
        math_008_4.inputs[0].default_value = 1.0
        #Value_002
        math_008_4.inputs[2].default_value = 0.5

        #node Math.009
        math_009_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_009_4.name = "Math.009"
        math_009_4.operation = 'MULTIPLY'
        math_009_4.use_clamp = False
        #Value_002
        math_009_4.inputs[2].default_value = 0.5

        #node Math.004
        math_004_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_004_4.name = "Math.004"
        math_004_4.operation = 'ADD'
        math_004_4.use_clamp = False
        #Value
        math_004_4.inputs[0].default_value = 2.0
        #Value_002
        math_004_4.inputs[2].default_value = 0.5

        #node Math.005
        math_005_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_005_4.name = "Math.005"
        math_005_4.operation = 'DIVIDE'
        math_005_4.use_clamp = False
        #Value
        math_005_4.inputs[0].default_value = 2.0
        #Value_002
        math_005_4.inputs[2].default_value = 0.5

        #node Math.007
        math_007_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_007_4.name = "Math.007"
        math_007_4.operation = 'MULTIPLY'
        math_007_4.use_clamp = False
        #Value
        math_007_4.inputs[0].default_value = 16.0
        #Value_002
        math_007_4.inputs[2].default_value = 0.5

        #node Math.001
        math_001_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_001_1.name = "Math.001"
        math_001_1.operation = 'ADD'
        math_001_1.use_clamp = False
        #Value
        math_001_1.inputs[0].default_value = 1.0
        #Value_002
        math_001_1.inputs[2].default_value = 0.5

        #node Math.002
        math_002_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_002_4.name = "Math.002"
        math_002_4.operation = 'DIVIDE'
        math_002_4.use_clamp = False
        #Value
        math_002_4.inputs[0].default_value = 2.0
        #Value_002
        math_002_4.inputs[2].default_value = 0.5

        #node Math.003
        math_003_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_003_4.name = "Math.003"
        math_003_4.operation = 'SQRT'
        math_003_4.use_clamp = False
        #Value_001
        math_003_4.inputs[1].default_value = 0.5
        #Value_002
        math_003_4.inputs[2].default_value = 0.5

        #node Math
        math_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_1.name = "Math"
        math_1.operation = 'MULTIPLY'
        math_1.use_clamp = False
        #Value
        math_1.inputs[0].default_value = 18.0
        #Value_002
        math_1.inputs[2].default_value = 0.5

        #node Math.006
        math_006_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_006_4.name = "Math.006"
        math_006_4.operation = 'SQRT'
        math_006_4.use_clamp = False
        #Value_001
        math_006_4.inputs[1].default_value = 0.5
        #Value_002
        math_006_4.inputs[2].default_value = 0.5

        #node Math.010
        math_010_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_010_4.name = "Math.010"
        math_010_4.operation = 'MAXIMUM'
        math_010_4.use_clamp = False
        #Value_001
        math_010_4.inputs[1].default_value = 0.0078119998797774315
        #Value_002
        math_010_4.inputs[2].default_value = 0.5

        #node Math.017
        math_017_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_017_4.name = "Math.017"
        math_017_4.operation = 'SUBTRACT'
        math_017_4.use_clamp = False
        #Value
        math_017_4.inputs[0].default_value = 1.0
        #Value_002
        math_017_4.inputs[2].default_value = 0.5

        #node Math.020
        math_020_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_020_4.name = "Math.020"
        math_020_4.operation = 'MAXIMUM'
        math_020_4.use_clamp = False
        #Value_001
        math_020_4.inputs[1].default_value = 0.05000000074505806
        #Value_002
        math_020_4.inputs[2].default_value = 0.5

        #node Math.034
        math_034_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_034_1.name = "Math.034"
        math_034_1.operation = 'SUBTRACT'
        math_034_1.use_clamp = False
        #Value
        math_034_1.inputs[0].default_value = 1.0
        #Value_002
        math_034_1.inputs[2].default_value = 0.5

        #node Math.035
        math_035_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_035_1.name = "Math.035"
        math_035_1.operation = 'MAXIMUM'
        math_035_1.use_clamp = False
        #Value_001
        math_035_1.inputs[1].default_value = 0.05000000074505806
        #Value_002
        math_035_1.inputs[2].default_value = 0.5

        #node Math.041
        math_041_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_041_1.name = "Math.041"
        math_041_1.operation = 'SQRT'
        math_041_1.use_clamp = False
        #Value_001
        math_041_1.inputs[1].default_value = 0.5
        #Value_002
        math_041_1.inputs[2].default_value = 0.5

        #node Math.028
        math_028_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_028_1.name = "Math.028"
        math_028_1.operation = 'MULTIPLY'
        math_028_1.use_clamp = False
        #Value
        math_028_1.inputs[0].default_value = 0.8999999761581421
        #Value_002
        math_028_1.inputs[2].default_value = 0.5

        #node Math.037
        math_037_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_037_1.name = "Math.037"
        math_037_1.operation = 'MAXIMUM'
        math_037_1.use_clamp = False
        #Value
        math_037_1.inputs[0].default_value = 0.0
        #Value_002
        math_037_1.inputs[2].default_value = 0.5

        #node Math.036
        math_036_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_036_1.name = "Math.036"
        math_036_1.operation = 'SUBTRACT'
        math_036_1.use_clamp = False
        #Value
        math_036_1.inputs[0].default_value = 1.0
        #Value_002
        math_036_1.inputs[2].default_value = 0.5

        #node Math.038
        math_038_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_038_1.name = "Math.038"
        math_038_1.operation = 'MULTIPLY'
        math_038_1.use_clamp = False
        #Value
        math_038_1.inputs[0].default_value = 0.8999999761581421
        #Value_002
        math_038_1.inputs[2].default_value = 0.5

        #node Math.042
        math_042_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_042_1.name = "Math.042"
        math_042_1.operation = 'SQRT'
        math_042_1.use_clamp = False
        #Value_001
        math_042_1.inputs[1].default_value = 0.5
        #Value_002
        math_042_1.inputs[2].default_value = 0.5

        #node Math.025
        math_025_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_025_1.name = "Math.025"
        math_025_1.operation = 'MAXIMUM'
        math_025_1.use_clamp = False
        #Value
        math_025_1.inputs[0].default_value = 0.0
        #Value_002
        math_025_1.inputs[2].default_value = 0.5

        #node Math.045
        math_045_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_045_1.name = "Math.045"
        math_045_1.operation = 'MULTIPLY'
        math_045_1.use_clamp = False
        #Value_002
        math_045_1.inputs[2].default_value = 0.5

        #node Reroute.001
        reroute_001_3 = nodegroup_003.nodes.new("NodeReroute")
        reroute_001_3.name = "Reroute.001"
        #node Reroute.002
        reroute_002_4 = nodegroup_003.nodes.new("NodeReroute")
        reroute_002_4.name = "Reroute.002"
        #node Math.044
        math_044_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_044_1.name = "Math.044"
        math_044_1.operation = 'MULTIPLY'
        math_044_1.use_clamp = False
        #Value_002
        math_044_1.inputs[2].default_value = 0.5

        #node Mix
        mix_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_1.name = "Mix"
        mix_1.blend_type = 'MIX'
        mix_1.clamp_factor = True
        mix_1.clamp_result = False
        mix_1.data_type = 'FLOAT'
        mix_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_1.inputs[2].default_value = 0.20000000298023224
        #B_Float
        mix_1.inputs[3].default_value = 0.8999999761581421
        #A_Vector
        mix_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Math.040
        math_040_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_040_1.name = "Math.040"
        math_040_1.operation = 'MAXIMUM'
        math_040_1.use_clamp = False
        #Value
        math_040_1.inputs[0].default_value = 0.0
        #Value_002
        math_040_1.inputs[2].default_value = 0.5

        #node Math.046
        math_046_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_046_1.name = "Math.046"
        math_046_1.operation = 'MULTIPLY'
        math_046_1.use_clamp = False
        #Value_002
        math_046_1.inputs[2].default_value = 0.5

        #node Reroute.004
        reroute_004_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_004_1.name = "Reroute.004"
        #node Reroute.003
        reroute_003_3 = nodegroup_003.nodes.new("NodeReroute")
        reroute_003_3.name = "Reroute.003"
        #node Math.047
        math_047_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_047_1.name = "Math.047"
        math_047_1.operation = 'MULTIPLY'
        math_047_1.use_clamp = False
        #Value_002
        math_047_1.inputs[2].default_value = 0.5

        #node Mix.001
        mix_001_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_001_1.name = "Mix.001"
        mix_001_1.blend_type = 'MIX'
        mix_001_1.clamp_factor = True
        mix_001_1.clamp_result = False
        mix_001_1.data_type = 'FLOAT'
        mix_001_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_001_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_001_1.inputs[2].default_value = 0.20000000298023224
        #B_Float
        mix_001_1.inputs[3].default_value = 0.8999999761581421
        #A_Vector
        mix_001_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_001_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_001_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_001_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Math.043
        math_043_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_043_1.name = "Math.043"
        math_043_1.operation = 'SQRT'
        math_043_1.use_clamp = False
        #Value_001
        math_043_1.inputs[1].default_value = 0.5
        #Value_002
        math_043_1.inputs[2].default_value = 0.5

        #node Math.027
        math_027_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_027_1.name = "Math.027"
        math_027_1.operation = 'POWER'
        math_027_1.use_clamp = False
        #Value_001
        math_027_1.inputs[1].default_value = 6.0
        #Value_002
        math_027_1.inputs[2].default_value = 0.5

        #node Math.031
        math_031_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_031_1.name = "Math.031"
        math_031_1.operation = 'MULTIPLY'
        math_031_1.use_clamp = False
        #Value_001
        math_031_1.inputs[1].default_value = 0.699999988079071
        #Value_002
        math_031_1.inputs[2].default_value = 0.5

        #node Math.030
        math_030_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_030_1.name = "Math.030"
        math_030_1.operation = 'SUBTRACT'
        math_030_1.use_clamp = False
        #Value
        math_030_1.inputs[0].default_value = 1.0
        #Value_002
        math_030_1.inputs[2].default_value = 0.5

        #node Math.032
        math_032_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_032_1.name = "Math.032"
        math_032_1.operation = 'POWER'
        math_032_1.use_clamp = False
        #Value_001
        math_032_1.inputs[1].default_value = 6.0
        #Value_002
        math_032_1.inputs[2].default_value = 0.5

        #node Math.033
        math_033_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_033_1.name = "Math.033"
        math_033_1.operation = 'SQRT'
        math_033_1.use_clamp = False
        #Value_001
        math_033_1.inputs[1].default_value = 0.5
        #Value_002
        math_033_1.inputs[2].default_value = 0.5

        #node Mix.003
        mix_003_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_003_1.name = "Mix.003"
        mix_003_1.blend_type = 'MIX'
        mix_003_1.clamp_factor = True
        mix_003_1.clamp_result = False
        mix_003_1.data_type = 'FLOAT'
        mix_003_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_003_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_003_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_003_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_003_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_003_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.005
        mix_005_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_005_1.name = "Mix.005"
        mix_005_1.blend_type = 'MIX'
        mix_005_1.clamp_factor = True
        mix_005_1.clamp_result = False
        mix_005_1.data_type = 'FLOAT'
        mix_005_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_005_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_005_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_005_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_005_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_005_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.010
        mix_010_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_010_1.name = "Mix.010"
        mix_010_1.blend_type = 'MIX'
        mix_010_1.clamp_factor = True
        mix_010_1.clamp_result = False
        mix_010_1.data_type = 'FLOAT'
        mix_010_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_010_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_010_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_010_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_010_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_010_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.011
        mix_011_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_011_1.name = "Mix.011"
        mix_011_1.blend_type = 'MIX'
        mix_011_1.clamp_factor = True
        mix_011_1.clamp_result = False
        mix_011_1.data_type = 'FLOAT'
        mix_011_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_011_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_011_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_011_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_011_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_011_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.002
        mix_002_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_002_1.name = "Mix.002"
        mix_002_1.blend_type = 'MIX'
        mix_002_1.clamp_factor = True
        mix_002_1.clamp_result = False
        mix_002_1.data_type = 'FLOAT'
        mix_002_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_002_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_002_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_002_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_002_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_002_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.004
        mix_004_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_004_1.name = "Mix.004"
        mix_004_1.blend_type = 'MIX'
        mix_004_1.clamp_factor = True
        mix_004_1.clamp_result = False
        mix_004_1.data_type = 'FLOAT'
        mix_004_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_004_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_004_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_004_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_004_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_004_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.007
        mix_007_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_007_1.name = "Mix.007"
        mix_007_1.blend_type = 'MIX'
        mix_007_1.clamp_factor = True
        mix_007_1.clamp_result = False
        mix_007_1.data_type = 'FLOAT'
        mix_007_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_007_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_007_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_007_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_007_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_007_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.006
        mix_006_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_006_1.name = "Mix.006"
        mix_006_1.blend_type = 'MIX'
        mix_006_1.clamp_factor = True
        mix_006_1.clamp_result = False
        mix_006_1.data_type = 'FLOAT'
        mix_006_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_006_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_006_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_006_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_006_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_006_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.008
        mix_008_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_008_1.name = "Mix.008"
        mix_008_1.blend_type = 'MIX'
        mix_008_1.clamp_factor = True
        mix_008_1.clamp_result = False
        mix_008_1.data_type = 'FLOAT'
        mix_008_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_008_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_008_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_008_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_008_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_008_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.009
        mix_009_1 = nodegroup_003.nodes.new("ShaderNodeMix")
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

        #node Mix.013
        mix_013_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_013_1.name = "Mix.013"
        mix_013_1.blend_type = 'MIX'
        mix_013_1.clamp_factor = True
        mix_013_1.clamp_result = False
        mix_013_1.data_type = 'FLOAT'
        mix_013_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_013_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_013_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_013_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_013_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_013_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.012
        mix_012_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_012_1.name = "Mix.012"
        mix_012_1.blend_type = 'MIX'
        mix_012_1.clamp_factor = True
        mix_012_1.clamp_result = False
        mix_012_1.data_type = 'FLOAT'
        mix_012_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_012_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_012_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_012_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_012_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_012_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.014
        mix_014_1 = nodegroup_003.nodes.new("ShaderNodeMix")
        mix_014_1.name = "Mix.014"
        mix_014_1.blend_type = 'MIX'
        mix_014_1.clamp_factor = True
        mix_014_1.clamp_result = False
        mix_014_1.data_type = 'FLOAT'
        mix_014_1.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_014_1.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_014_1.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_014_1.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_014_1.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_014_1.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Math.024
        math_024_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_024_1.name = "Math.024"
        math_024_1.operation = 'SUBTRACT'
        math_024_1.use_clamp = False
        #Value
        math_024_1.inputs[0].default_value = 1.0
        #Value_002
        math_024_1.inputs[2].default_value = 0.5

        #node Math.048
        math_048_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_048_2.name = "Math.048"
        math_048_2.operation = 'MULTIPLY'
        math_048_2.use_clamp = False
        #Value_002
        math_048_2.inputs[2].default_value = 0.5

        #node Reroute
        reroute_3 = nodegroup_003.nodes.new("NodeReroute")
        reroute_3.name = "Reroute"
        #node Math.039
        math_039_1 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_039_1.name = "Math.039"
        math_039_1.operation = 'SUBTRACT'
        math_039_1.use_clamp = False
        #Value
        math_039_1.inputs[0].default_value = 1.0
        #Value_002
        math_039_1.inputs[2].default_value = 0.5

        #node Math.049
        math_049_2 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_049_2.name = "Math.049"
        math_049_2.operation = 'MULTIPLY'
        math_049_2.use_clamp = False
        #Value_002
        math_049_2.inputs[2].default_value = 0.5

        #node Group Input
        group_input_6 = nodegroup_003.nodes.new("NodeGroupInput")
        group_input_6.name = "Group Input"
        #nodegroup_003 inputs
        #input Selector
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketFloat', "Selector", default_value=1.0, min_value=1.0, max_value=14.0, attribute_domain='POINT')

        #input Gloss
        compat.new_group_socket(nodegroup_003, 'INPUT', 'NodeSocketFloat', "Gloss", default_value=0.0, min_value=-3.402820018375656e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)



        #node Group Output
        group_output_6 = nodegroup_003.nodes.new("NodeGroupOutput")
        group_output_6.name = "Group Output"
        group_output_6.is_active_output = True
        #nodegroup_003 outputs
        #output Roughness
        compat.new_group_socket(nodegroup_003, 'OUTPUT', 'NodeSocketFloat', "Roughness", default_value=0.0, min_value=-3.4028234663852886e+38, max_value=3.4028234663852886e+38, attribute_domain='POINT', hide_value=True)



        #node Reroute.012
        reroute_012_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_012_1.name = "Reroute.012"
        #node Reroute.011
        reroute_011_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_011_1.name = "Reroute.011"
        #node Reroute.016
        reroute_016_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_016_1.name = "Reroute.016"
        #node Reroute.018
        reroute_018_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_018_1.name = "Reroute.018"
        #node Reroute.017
        reroute_017_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_017_1.name = "Reroute.017"
        #node Reroute.009
        reroute_009_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_009_1.name = "Reroute.009"
        #node Reroute.008
        reroute_008_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_008_1.name = "Reroute.008"
        #node Reroute.010
        reroute_010_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_010_1.name = "Reroute.010"
        #node Reroute.006
        reroute_006_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_006_1.name = "Reroute.006"
        #node Reroute.007
        reroute_007_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_007_1.name = "Reroute.007"
        #node Reroute.005
        reroute_005_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_005_1.name = "Reroute.005"
        #node Reroute.014
        reroute_014_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_014_1.name = "Reroute.014"
        #node Reroute.013
        reroute_013_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_013_1.name = "Reroute.013"
        #node Reroute.015
        reroute_015_1 = nodegroup_003.nodes.new("NodeReroute")
        reroute_015_1.name = "Reroute.015"
        #node Map Range
        map_range_2 = nodegroup_003.nodes.new("ShaderNodeMapRange")
        map_range_2.name = "Map Range"
        map_range_2.clamp = False
        map_range_2.data_type = 'FLOAT'
        map_range_2.interpolation_type = 'LINEAR'
        #From Min
        map_range_2.inputs[1].default_value = 1.0
        #From Max
        map_range_2.inputs[2].default_value = 14.0
        #To Min
        map_range_2.inputs[3].default_value = 0.0
        #To Max
        map_range_2.inputs[4].default_value = 13.0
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

        #node Group
        group_1 = nodegroup_003.nodes.new("ShaderNodeGroup")
        group_1.name = "Group"
        group_1.node_tree = nodegroup_001

        #node Math.012
        math_012_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_012_4.name = "Math.012"
        math_012_4.operation = 'MULTIPLY'
        math_012_4.use_clamp = False
        #Value_002
        math_012_4.inputs[2].default_value = 0.5

        #node Math.013
        math_013_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_013_4.name = "Math.013"
        math_013_4.operation = 'MAXIMUM'
        math_013_4.use_clamp = False
        #Value_001
        math_013_4.inputs[1].default_value = 0.0078119998797774315
        #Value_002
        math_013_4.inputs[2].default_value = 0.5

        #node Math.019
        math_019_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_019_4.name = "Math.019"
        math_019_4.operation = 'SUBTRACT'
        math_019_4.use_clamp = False
        #Value
        math_019_4.inputs[0].default_value = 1.0
        #Value_002
        math_019_4.inputs[2].default_value = 0.5

        #node Math.021
        math_021_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_021_4.name = "Math.021"
        math_021_4.operation = 'MAXIMUM'
        math_021_4.use_clamp = False
        #Value_001
        math_021_4.inputs[1].default_value = 0.0078119998797774315
        #Value_002
        math_021_4.inputs[2].default_value = 0.5

        #node Math.015
        math_015_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_015_4.name = "Math.015"
        math_015_4.operation = 'SQRT'
        math_015_4.use_clamp = False
        #Value_001
        math_015_4.inputs[1].default_value = 0.5
        #Value_002
        math_015_4.inputs[2].default_value = 0.5

        #node Math.018
        math_018_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_018_4.name = "Math.018"
        math_018_4.operation = 'SUBTRACT'
        math_018_4.use_clamp = False
        #Value
        math_018_4.inputs[0].default_value = 1.0
        #Value_002
        math_018_4.inputs[2].default_value = 0.5

        #node Math.016
        math_016_4 = nodegroup_003.nodes.new("ShaderNodeMath")
        math_016_4.name = "Math.016"
        math_016_4.operation = 'MAXIMUM'
        math_016_4.use_clamp = False
        #Value_001
        math_016_4.inputs[1].default_value = 0.0078125
        #Value_002
        math_016_4.inputs[2].default_value = 0.5

        #Set parents
        math_029_1.parent = frame_009_1
        math_026_1.parent = frame_009_1
        math_022_4.parent = frame_007_1
        math_023_4.parent = frame_007_1
        math_014_4.parent = frame_003_1
        math_011_4.parent = frame_003_1
        math_008_4.parent = frame_002_1
        math_009_4.parent = frame_002_1
        math_004_4.parent = frame_001_1
        math_005_4.parent = frame_001_1
        math_007_4.parent = frame_001_1
        math_001_1.parent = frame_1
        math_002_4.parent = frame_1
        math_003_4.parent = frame_1
        math_1.parent = frame_1
        math_006_4.parent = frame_001_1
        math_010_4.parent = frame_002_1
        math_017_4.parent = frame_006_1
        math_020_4.parent = frame_006_1
        math_034_1.parent = frame_011_1
        math_035_1.parent = frame_011_1
        math_041_1.parent = frame_011_1
        math_028_1.parent = frame_007_1
        math_037_1.parent = frame_012_1
        math_036_1.parent = frame_012_1
        math_038_1.parent = frame_012_1
        math_042_1.parent = frame_012_1
        math_025_1.parent = frame_008_2
        math_045_1.parent = frame_008_2
        reroute_001_3.parent = frame_008_2
        reroute_002_4.parent = frame_008_2
        math_044_1.parent = frame_008_2
        mix_1.parent = frame_008_2
        math_040_1.parent = frame_013_1
        math_046_1.parent = frame_013_1
        reroute_004_1.parent = frame_013_1
        reroute_003_3.parent = frame_013_1
        math_047_1.parent = frame_013_1
        mix_001_1.parent = frame_013_1
        math_043_1.parent = frame_013_1
        math_027_1.parent = frame_009_1
        math_031_1.parent = frame_010_1
        math_030_1.parent = frame_010_1
        math_032_1.parent = frame_010_1
        math_033_1.parent = frame_010_1
        math_024_1.parent = frame_008_2
        math_048_2.parent = frame_008_2
        math_039_1.parent = frame_013_1
        math_049_2.parent = frame_013_1
        math_012_4.parent = frame_003_1
        math_013_4.parent = frame_003_1
        math_019_4.parent = frame_005_1
        math_021_4.parent = frame_005_1
        math_015_4.parent = frame_004_1
        math_018_4.parent = frame_004_1
        math_016_4.parent = frame_004_1

        #Set locations
        frame_009_1.location = (-3.0, -2669.0)
        frame_007_1.location = (-8.0, -475.0)
        frame_003_1.location = (0.0, -240.0)
        frame_002_1.location = (-10.0, 20.0)
        frame_001_1.location = (-9.0, 175.0)
        frame_1.location = (-9.0, 435.0)
        frame_006_1.location = (-8.0, 5.0)
        frame_011_1.location = (-8.0, -235.0)
        frame_012_1.location = (-8.0, -700.0)
        frame_008_2.location = (12.0, -1019.0)
        frame_013_1.location = (-43.0, -1320.0)
        frame_010_1.location = (-13.0, -2909.0)
        frame_005_1.location = (-10.0, -500.0)
        frame_004_1.location = (0.0, -760.0)
        math_029_1.location = (-387.0, 469.0)
        math_026_1.location = (-207.0, 469.0)
        math_022_4.location = (-382.0, -645.0)
        math_023_4.location = (-206.54116821289062, -647.250732421875)
        math_014_4.location = (-10.0, 360.0)
        math_011_4.location = (-390.0, 360.0)
        math_008_4.location = (-380.0, 360.0)
        math_009_4.location = (-180.0, 360.0)
        math_004_4.location = (-206.64356994628906, 465.12322998046875)
        math_005_4.location = (-33.98015594482422, 455.095703125)
        math_007_4.location = (-380.9010925292969, 454.980224609375)
        math_001_1.location = (-206.64356994628906, 465.12322998046875)
        math_002_4.location = (-33.98015594482422, 455.095703125)
        math_003_4.location = (139.93447875976562, 447.5750732421875)
        math_1.location = (-380.9010925292969, 454.980224609375)
        math_006_4.location = (139.93447875976562, 447.5750732421875)
        math_010_4.location = (10.0, 360.0)
        math_017_4.location = (-382.0, -645.0)
        math_020_4.location = (-162.0, -645.0)
        math_034_1.location = (-382.0, -645.0)
        math_035_1.location = (-162.0, -645.0)
        math_041_1.location = (24.85565185546875, -669.9462890625)
        math_028_1.location = (-26.541168212890625, -647.250732421875)
        math_037_1.location = (-202.0, -660.0)
        math_036_1.location = (-382.0, -660.0)
        math_038_1.location = (-22.0, -660.0)
        math_042_1.location = (138.0, -660.0)
        math_025_1.location = (-222.0, -629.0)
        math_045_1.location = (-42.0, -629.0)
        reroute_001_3.location = (-42.0, -609.0)
        reroute_002_4.location = (118.0, -609.0)
        math_044_1.location = (158.0, -629.0)
        mix_1.location = (338.0, -629.0)
        math_040_1.location = (-167.0, -628.0)
        math_046_1.location = (-7.0, -628.0)
        reroute_004_1.location = (-7.0, -608.0)
        reroute_003_3.location = (153.0, -608.0)
        math_047_1.location = (193.0, -628.0)
        mix_001_1.location = (373.0, -628.0)
        math_043_1.location = (553.0, -628.0)
        math_027_1.location = (-27.0, 469.0)
        math_031_1.location = (-377.0, 469.0)
        math_030_1.location = (-197.0, 469.0)
        math_032_1.location = (-17.0, 469.0)
        math_033_1.location = (163.0, 469.0)
        mix_003_1.location = (1960.0, 1080.0)
        mix_005_1.location = (2520.0, 680.0)
        mix_010_1.location = (2880.0, 420.0)
        mix_011_1.location = (3620.0, -100.0)
        mix_002_1.location = (1776.0675048828125, 1225.52001953125)
        mix_004_1.location = (2140.0, 940.0)
        mix_007_1.location = (2340.0, 820.0)
        mix_006_1.location = (2700.0, 540.0)
        mix_008_1.location = (3060.0, 280.0)
        mix_009_1.location = (3240.0, 140.0)
        mix_013_1.location = (3440.0, 20.0)
        mix_012_1.location = (3800.0, -240.0)
        mix_014_1.location = (3980.0, -340.0)
        math_024_1.location = (-412.0, -621.0)
        math_048_2.location = (-592.0, -621.0)
        reroute_3.location = (-1660.0, -1760.0)
        math_039_1.location = (-357.0, -620.0)
        math_049_2.location = (-537.0, -620.0)
        group_input_6.location = (-2280.0, -940.0)
        group_output_6.location = (4640.607421875, 277.9932556152344)
        reroute_012_1.location = (907.3662109375, -634.732666015625)
        reroute_011_1.location = (907.3662109375, -674.732666015625)
        reroute_016_1.location = (907.3662109375, -714.732666015625)
        reroute_018_1.location = (719.2772827148438, 1037.1004638671875)
        reroute_017_1.location = (719.2772827148438, 977.7977294921875)
        reroute_009_1.location = (2172.573486328125, -1522.1517333984375)
        reroute_008_1.location = (2172.573486328125, -1562.1517333984375)
        reroute_010_1.location = (2172.573486328125, -1602.1517333984375)
        reroute_006_1.location = (2182.156494140625, -1769.50390625)
        reroute_007_1.location = (2182.156494140625, -1729.50390625)
        reroute_005_1.location = (2182.156494140625, -1809.50390625)
        reroute_014_1.location = (922.0013427734375, -464.64141845703125)
        reroute_013_1.location = (922.0013427734375, -504.64141845703125)
        reroute_015_1.location = (922.0013427734375, -544.6414184570312)
        map_range_2.location = (-1620.8477783203125, -951.176513671875)
        group_1.location = (1434.4483642578125, -817.4617309570312)
        math_012_4.location = (-190.0, 360.0)
        math_013_4.location = (170.0, 360.0)
        math_019_4.location = (-380.0, 360.0)
        math_021_4.location = (-79.46914672851562, 351.0947265625)
        math_015_4.location = (-10.0, 360.0)
        math_018_4.location = (-390.0, 360.0)
        math_016_4.location = (170.0, 360.0)

        #Set dimensions
        frame_009_1.width, frame_009_1.height = 560.0, 224.0
        frame_007_1.width, frame_007_1.height = 555.0, 226.0
        frame_003_1.width, frame_003_1.height = 760.0, 224.0
        frame_002_1.width, frame_002_1.height = 590.0, 224.0
        frame_001_1.width, frame_001_1.height = 721.0, 234.0
        frame_1.width, frame_1.height = 721.0, 234.0
        frame_006_1.width, frame_006_1.height = 420.0, 224.0
        frame_011_1.width, frame_011_1.height = 607.0, 227.0
        frame_012_1.width, frame_012_1.height = 720.0, 224.0
        frame_008_2.width, frame_008_2.height = 1130.0, 276.0
        frame_013_1.width, frame_013_1.height = 1290.0, 276.0
        frame_010_1.width, frame_010_1.height = 740.0, 224.0
        frame_005_1.width, frame_005_1.height = 501.0, 233.0
        frame_004_1.width, frame_004_1.height = 760.0, 224.0
        math_029_1.width, math_029_1.height = 140.0, 100.0
        math_026_1.width, math_026_1.height = 140.0, 100.0
        math_022_4.width, math_022_4.height = 140.0, 100.0
        math_023_4.width, math_023_4.height = 140.0, 100.0
        math_014_4.width, math_014_4.height = 140.0, 100.0
        math_011_4.width, math_011_4.height = 140.0, 100.0
        math_008_4.width, math_008_4.height = 140.0, 100.0
        math_009_4.width, math_009_4.height = 140.0, 100.0
        math_004_4.width, math_004_4.height = 140.0, 100.0
        math_005_4.width, math_005_4.height = 140.0, 100.0
        math_007_4.width, math_007_4.height = 140.0, 100.0
        math_001_1.width, math_001_1.height = 140.0, 100.0
        math_002_4.width, math_002_4.height = 140.0, 100.0
        math_003_4.width, math_003_4.height = 140.0, 100.0
        math_1.width, math_1.height = 140.0, 100.0
        math_006_4.width, math_006_4.height = 140.0, 100.0
        math_010_4.width, math_010_4.height = 140.0, 100.0
        math_017_4.width, math_017_4.height = 140.0, 100.0
        math_020_4.width, math_020_4.height = 140.0, 100.0
        math_034_1.width, math_034_1.height = 140.0, 100.0
        math_035_1.width, math_035_1.height = 140.0, 100.0
        math_041_1.width, math_041_1.height = 140.0, 100.0
        math_028_1.width, math_028_1.height = 140.0, 100.0
        math_037_1.width, math_037_1.height = 140.0, 100.0
        math_036_1.width, math_036_1.height = 140.0, 100.0
        math_038_1.width, math_038_1.height = 140.0, 100.0
        math_042_1.width, math_042_1.height = 140.0, 100.0
        math_025_1.width, math_025_1.height = 140.0, 100.0
        math_045_1.width, math_045_1.height = 140.0, 100.0
        reroute_001_3.width, reroute_001_3.height = 16.0, 100.0
        reroute_002_4.width, reroute_002_4.height = 16.0, 100.0
        math_044_1.width, math_044_1.height = 140.0, 100.0
        mix_1.width, mix_1.height = 140.0, 100.0
        math_040_1.width, math_040_1.height = 140.0, 100.0
        math_046_1.width, math_046_1.height = 140.0, 100.0
        reroute_004_1.width, reroute_004_1.height = 16.0, 100.0
        reroute_003_3.width, reroute_003_3.height = 16.0, 100.0
        math_047_1.width, math_047_1.height = 140.0, 100.0
        mix_001_1.width, mix_001_1.height = 140.0, 100.0
        math_043_1.width, math_043_1.height = 140.0, 100.0
        math_027_1.width, math_027_1.height = 140.0, 100.0
        math_031_1.width, math_031_1.height = 140.0, 100.0
        math_030_1.width, math_030_1.height = 140.0, 100.0
        math_032_1.width, math_032_1.height = 140.0, 100.0
        math_033_1.width, math_033_1.height = 140.0, 100.0
        mix_003_1.width, mix_003_1.height = 140.0, 100.0
        mix_005_1.width, mix_005_1.height = 140.0, 100.0
        mix_010_1.width, mix_010_1.height = 140.0, 100.0
        mix_011_1.width, mix_011_1.height = 140.0, 100.0
        mix_002_1.width, mix_002_1.height = 140.0, 100.0
        mix_004_1.width, mix_004_1.height = 140.0, 100.0
        mix_007_1.width, mix_007_1.height = 140.0, 100.0
        mix_006_1.width, mix_006_1.height = 140.0, 100.0
        mix_008_1.width, mix_008_1.height = 140.0, 100.0
        mix_009_1.width, mix_009_1.height = 140.0, 100.0
        mix_013_1.width, mix_013_1.height = 140.0, 100.0
        mix_012_1.width, mix_012_1.height = 140.0, 100.0
        mix_014_1.width, mix_014_1.height = 140.0, 100.0
        math_024_1.width, math_024_1.height = 140.0, 100.0
        math_048_2.width, math_048_2.height = 140.0, 100.0
        reroute_3.width, reroute_3.height = 16.0, 100.0
        math_039_1.width, math_039_1.height = 140.0, 100.0
        math_049_2.width, math_049_2.height = 140.0, 100.0
        group_input_6.width, group_input_6.height = 140.0, 100.0
        group_output_6.width, group_output_6.height = 140.0, 100.0
        reroute_012_1.width, reroute_012_1.height = 16.0, 100.0
        reroute_011_1.width, reroute_011_1.height = 16.0, 100.0
        reroute_016_1.width, reroute_016_1.height = 16.0, 100.0
        reroute_018_1.width, reroute_018_1.height = 16.0, 100.0
        reroute_017_1.width, reroute_017_1.height = 16.0, 100.0
        reroute_009_1.width, reroute_009_1.height = 16.0, 100.0
        reroute_008_1.width, reroute_008_1.height = 16.0, 100.0
        reroute_010_1.width, reroute_010_1.height = 16.0, 100.0
        reroute_006_1.width, reroute_006_1.height = 16.0, 100.0
        reroute_007_1.width, reroute_007_1.height = 16.0, 100.0
        reroute_005_1.width, reroute_005_1.height = 16.0, 100.0
        reroute_014_1.width, reroute_014_1.height = 16.0, 100.0
        reroute_013_1.width, reroute_013_1.height = 16.0, 100.0
        reroute_015_1.width, reroute_015_1.height = 16.0, 100.0
        map_range_2.width, map_range_2.height = 140.0, 100.0
        group_1.width, group_1.height = 140.0, 100.0
        math_012_4.width, math_012_4.height = 140.0, 100.0
        math_013_4.width, math_013_4.height = 140.0, 100.0
        math_019_4.width, math_019_4.height = 140.0, 100.0
        math_021_4.width, math_021_4.height = 140.0, 100.0
        math_015_4.width, math_015_4.height = 140.0, 100.0
        math_018_4.width, math_018_4.height = 140.0, 100.0
        math_016_4.width, math_016_4.height = 140.0, 100.0

        #initialize nodegroup_003 links
        #math_002_4.Value -> math_003_4.Value
        nodegroup_003.links.new(math_002_4.outputs[0], math_003_4.inputs[0])
        #math_1.Value -> math_001_1.Value
        nodegroup_003.links.new(math_1.outputs[0], math_001_1.inputs[1])
        #math_001_1.Value -> math_002_4.Value
        nodegroup_003.links.new(math_001_1.outputs[0], math_002_4.inputs[1])
        #group_input_6.Gloss -> math_1.Value
        nodegroup_003.links.new(group_input_6.outputs[1], math_1.inputs[1])
        #math_005_4.Value -> math_006_4.Value
        nodegroup_003.links.new(math_005_4.outputs[0], math_006_4.inputs[0])
        #math_007_4.Value -> math_004_4.Value
        nodegroup_003.links.new(math_007_4.outputs[0], math_004_4.inputs[1])
        #math_004_4.Value -> math_005_4.Value
        nodegroup_003.links.new(math_004_4.outputs[0], math_005_4.inputs[1])
        #group_input_6.Gloss -> math_007_4.Value
        nodegroup_003.links.new(group_input_6.outputs[1], math_007_4.inputs[1])
        #group_input_6.Gloss -> math_008_4.Value
        nodegroup_003.links.new(group_input_6.outputs[1], math_008_4.inputs[1])
        #math_008_4.Value -> math_009_4.Value
        nodegroup_003.links.new(math_008_4.outputs[0], math_009_4.inputs[0])
        #math_008_4.Value -> math_009_4.Value
        nodegroup_003.links.new(math_008_4.outputs[0], math_009_4.inputs[1])
        #math_009_4.Value -> math_010_4.Value
        nodegroup_003.links.new(math_009_4.outputs[0], math_010_4.inputs[0])
        #math_011_4.Value -> math_012_4.Value
        nodegroup_003.links.new(math_011_4.outputs[0], math_012_4.inputs[0])
        #math_011_4.Value -> math_012_4.Value
        nodegroup_003.links.new(math_011_4.outputs[0], math_012_4.inputs[1])
        #group_input_6.Gloss -> math_011_4.Value
        nodegroup_003.links.new(group_input_6.outputs[1], math_011_4.inputs[1])
        #math_012_4.Value -> math_014_4.Value
        nodegroup_003.links.new(math_012_4.outputs[0], math_014_4.inputs[0])
        #math_014_4.Value -> math_013_4.Value
        nodegroup_003.links.new(math_014_4.outputs[0], math_013_4.inputs[0])
        #math_015_4.Value -> math_016_4.Value
        nodegroup_003.links.new(math_015_4.outputs[0], math_016_4.inputs[0])
        #group_input_6.Gloss -> math_019_4.Value
        nodegroup_003.links.new(group_input_6.outputs[1], math_019_4.inputs[1])
        #group_input_6.Gloss -> math_018_4.Value
        nodegroup_003.links.new(group_input_6.outputs[1], math_018_4.inputs[1])
        #math_019_4.Value -> math_021_4.Value
        nodegroup_003.links.new(math_019_4.outputs[0], math_021_4.inputs[0])
        #math_018_4.Value -> math_015_4.Value
        nodegroup_003.links.new(math_018_4.outputs[0], math_015_4.inputs[0])
        #math_017_4.Value -> math_020_4.Value
        nodegroup_003.links.new(math_017_4.outputs[0], math_020_4.inputs[0])
        #reroute_3.Output -> math_017_4.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_017_4.inputs[1])
        #math_029_1.Value -> math_026_1.Value
        nodegroup_003.links.new(math_029_1.outputs[0], math_026_1.inputs[1])
        #math_026_1.Value -> math_027_1.Value
        nodegroup_003.links.new(math_026_1.outputs[0], math_027_1.inputs[0])
        #math_032_1.Value -> math_033_1.Value
        nodegroup_003.links.new(math_032_1.outputs[0], math_033_1.inputs[0])
        #math_031_1.Value -> math_030_1.Value
        nodegroup_003.links.new(math_031_1.outputs[0], math_030_1.inputs[1])
        #math_030_1.Value -> math_032_1.Value
        nodegroup_003.links.new(math_030_1.outputs[0], math_032_1.inputs[0])
        #group_input_6.Gloss -> reroute_3.Input
        nodegroup_003.links.new(group_input_6.outputs[1], reroute_3.inputs[0])
        #reroute_3.Output -> math_022_4.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_022_4.inputs[1])
        #math_022_4.Value -> math_023_4.Value
        nodegroup_003.links.new(math_022_4.outputs[0], math_023_4.inputs[1])
        #math_023_4.Value -> math_028_1.Value
        nodegroup_003.links.new(math_023_4.outputs[0], math_028_1.inputs[1])
        #math_048_2.Value -> math_024_1.Value
        nodegroup_003.links.new(math_048_2.outputs[0], math_024_1.inputs[1])
        #reroute_3.Output -> math_029_1.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_029_1.inputs[0])
        #reroute_3.Output -> math_031_1.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_031_1.inputs[0])
        #math_034_1.Value -> math_035_1.Value
        nodegroup_003.links.new(math_034_1.outputs[0], math_035_1.inputs[0])
        #math_036_1.Value -> math_037_1.Value
        nodegroup_003.links.new(math_036_1.outputs[0], math_037_1.inputs[1])
        #math_037_1.Value -> math_038_1.Value
        nodegroup_003.links.new(math_037_1.outputs[0], math_038_1.inputs[1])
        #math_039_1.Value -> math_040_1.Value
        nodegroup_003.links.new(math_039_1.outputs[0], math_040_1.inputs[1])
        #mix_001_1.Result -> math_043_1.Value
        nodegroup_003.links.new(mix_001_1.outputs[0], math_043_1.inputs[0])
        #math_038_1.Value -> math_042_1.Value
        nodegroup_003.links.new(math_038_1.outputs[0], math_042_1.inputs[0])
        #math_035_1.Value -> math_041_1.Value
        nodegroup_003.links.new(math_035_1.outputs[0], math_041_1.inputs[0])
        #math_049_2.Value -> math_039_1.Value
        nodegroup_003.links.new(math_049_2.outputs[0], math_039_1.inputs[1])
        #reroute_3.Output -> math_036_1.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_036_1.inputs[1])
        #reroute_3.Output -> math_034_1.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_034_1.inputs[1])
        #math_024_1.Value -> math_025_1.Value
        nodegroup_003.links.new(math_024_1.outputs[0], math_025_1.inputs[1])
        #reroute_002_4.Output -> math_044_1.Value
        nodegroup_003.links.new(reroute_002_4.outputs[0], math_044_1.inputs[0])
        #math_025_1.Value -> math_045_1.Value
        nodegroup_003.links.new(math_025_1.outputs[0], math_045_1.inputs[0])
        #math_025_1.Value -> math_045_1.Value
        nodegroup_003.links.new(math_025_1.outputs[0], math_045_1.inputs[1])
        #math_045_1.Value -> math_044_1.Value
        nodegroup_003.links.new(math_045_1.outputs[0], math_044_1.inputs[1])
        #math_044_1.Value -> mix_1.Factor
        nodegroup_003.links.new(math_044_1.outputs[0], mix_1.inputs[0])
        #math_025_1.Value -> reroute_001_3.Input
        nodegroup_003.links.new(math_025_1.outputs[0], reroute_001_3.inputs[0])
        #reroute_001_3.Output -> reroute_002_4.Input
        nodegroup_003.links.new(reroute_001_3.outputs[0], reroute_002_4.inputs[0])
        #reroute_003_3.Output -> math_047_1.Value
        nodegroup_003.links.new(reroute_003_3.outputs[0], math_047_1.inputs[0])
        #math_046_1.Value -> math_047_1.Value
        nodegroup_003.links.new(math_046_1.outputs[0], math_047_1.inputs[1])
        #reroute_004_1.Output -> reroute_003_3.Input
        nodegroup_003.links.new(reroute_004_1.outputs[0], reroute_003_3.inputs[0])
        #math_040_1.Value -> math_046_1.Value
        nodegroup_003.links.new(math_040_1.outputs[0], math_046_1.inputs[1])
        #math_040_1.Value -> math_046_1.Value
        nodegroup_003.links.new(math_040_1.outputs[0], math_046_1.inputs[0])
        #math_040_1.Value -> reroute_004_1.Input
        nodegroup_003.links.new(math_040_1.outputs[0], reroute_004_1.inputs[0])
        #math_047_1.Value -> mix_001_1.Factor
        nodegroup_003.links.new(math_047_1.outputs[0], mix_001_1.inputs[0])
        #math_003_4.Value -> reroute_018_1.Input
        nodegroup_003.links.new(math_003_4.outputs[0], reroute_018_1.inputs[0])
        #math_006_4.Value -> reroute_017_1.Input
        nodegroup_003.links.new(math_006_4.outputs[0], reroute_017_1.inputs[0])
        #math_010_4.Value -> reroute_014_1.Input
        nodegroup_003.links.new(math_010_4.outputs[0], reroute_014_1.inputs[0])
        #math_013_4.Value -> reroute_013_1.Input
        nodegroup_003.links.new(math_013_4.outputs[0], reroute_013_1.inputs[0])
        #math_021_4.Value -> reroute_015_1.Input
        nodegroup_003.links.new(math_021_4.outputs[0], reroute_015_1.inputs[0])
        #math_016_4.Value -> reroute_012_1.Input
        nodegroup_003.links.new(math_016_4.outputs[0], reroute_012_1.inputs[0])
        #math_020_4.Value -> reroute_011_1.Input
        nodegroup_003.links.new(math_020_4.outputs[0], reroute_011_1.inputs[0])
        #math_041_1.Value -> reroute_016_1.Input
        nodegroup_003.links.new(math_041_1.outputs[0], reroute_016_1.inputs[0])
        #math_028_1.Value -> reroute_009_1.Input
        nodegroup_003.links.new(math_028_1.outputs[0], reroute_009_1.inputs[0])
        #math_042_1.Value -> reroute_008_1.Input
        nodegroup_003.links.new(math_042_1.outputs[0], reroute_008_1.inputs[0])
        #mix_1.Result -> reroute_010_1.Input
        nodegroup_003.links.new(mix_1.outputs[0], reroute_010_1.inputs[0])
        #math_043_1.Value -> reroute_007_1.Input
        nodegroup_003.links.new(math_043_1.outputs[0], reroute_007_1.inputs[0])
        #math_027_1.Value -> reroute_006_1.Input
        nodegroup_003.links.new(math_027_1.outputs[0], reroute_006_1.inputs[0])
        #math_033_1.Value -> reroute_005_1.Input
        nodegroup_003.links.new(math_033_1.outputs[0], reroute_005_1.inputs[0])
        #reroute_018_1.Output -> mix_002_1.A
        nodegroup_003.links.new(reroute_018_1.outputs[0], mix_002_1.inputs[2])
        #reroute_017_1.Output -> mix_002_1.B
        nodegroup_003.links.new(reroute_017_1.outputs[0], mix_002_1.inputs[3])
        #reroute_014_1.Output -> mix_003_1.B
        nodegroup_003.links.new(reroute_014_1.outputs[0], mix_003_1.inputs[3])
        #reroute_013_1.Output -> mix_004_1.B
        nodegroup_003.links.new(reroute_013_1.outputs[0], mix_004_1.inputs[3])
        #reroute_015_1.Output -> mix_007_1.B
        nodegroup_003.links.new(reroute_015_1.outputs[0], mix_007_1.inputs[3])
        #reroute_012_1.Output -> mix_005_1.B
        nodegroup_003.links.new(reroute_012_1.outputs[0], mix_005_1.inputs[3])
        #reroute_011_1.Output -> mix_006_1.B
        nodegroup_003.links.new(reroute_011_1.outputs[0], mix_006_1.inputs[3])
        #reroute_016_1.Output -> mix_010_1.B
        nodegroup_003.links.new(reroute_016_1.outputs[0], mix_010_1.inputs[3])
        #reroute_009_1.Output -> mix_008_1.B
        nodegroup_003.links.new(reroute_009_1.outputs[0], mix_008_1.inputs[3])
        #reroute_008_1.Output -> mix_009_1.B
        nodegroup_003.links.new(reroute_008_1.outputs[0], mix_009_1.inputs[3])
        #reroute_010_1.Output -> mix_013_1.B
        nodegroup_003.links.new(reroute_010_1.outputs[0], mix_013_1.inputs[3])
        #reroute_007_1.Output -> mix_011_1.B
        nodegroup_003.links.new(reroute_007_1.outputs[0], mix_011_1.inputs[3])
        #reroute_006_1.Output -> mix_012_1.B
        nodegroup_003.links.new(reroute_006_1.outputs[0], mix_012_1.inputs[3])
        #reroute_005_1.Output -> mix_014_1.B
        nodegroup_003.links.new(reroute_005_1.outputs[0], mix_014_1.inputs[3])
        #mix_002_1.Result -> mix_003_1.A
        nodegroup_003.links.new(mix_002_1.outputs[0], mix_003_1.inputs[2])
        #mix_003_1.Result -> mix_004_1.A
        nodegroup_003.links.new(mix_003_1.outputs[0], mix_004_1.inputs[2])
        #mix_004_1.Result -> mix_007_1.A
        nodegroup_003.links.new(mix_004_1.outputs[0], mix_007_1.inputs[2])
        #mix_007_1.Result -> mix_005_1.A
        nodegroup_003.links.new(mix_007_1.outputs[0], mix_005_1.inputs[2])
        #mix_005_1.Result -> mix_006_1.A
        nodegroup_003.links.new(mix_005_1.outputs[0], mix_006_1.inputs[2])
        #mix_006_1.Result -> mix_010_1.A
        nodegroup_003.links.new(mix_006_1.outputs[0], mix_010_1.inputs[2])
        #mix_010_1.Result -> mix_008_1.A
        nodegroup_003.links.new(mix_010_1.outputs[0], mix_008_1.inputs[2])
        #mix_008_1.Result -> mix_009_1.A
        nodegroup_003.links.new(mix_008_1.outputs[0], mix_009_1.inputs[2])
        #mix_009_1.Result -> mix_013_1.A
        nodegroup_003.links.new(mix_009_1.outputs[0], mix_013_1.inputs[2])
        #mix_013_1.Result -> mix_011_1.A
        nodegroup_003.links.new(mix_013_1.outputs[0], mix_011_1.inputs[2])
        #mix_011_1.Result -> mix_012_1.A
        nodegroup_003.links.new(mix_011_1.outputs[0], mix_012_1.inputs[2])
        #mix_012_1.Result -> mix_014_1.A
        nodegroup_003.links.new(mix_012_1.outputs[0], mix_014_1.inputs[2])
        #group_1.1 -> mix_002_1.Factor
        nodegroup_003.links.new(group_1.outputs[0], mix_002_1.inputs[0])
        #mix_014_1.Result -> group_output_6.Roughness
        nodegroup_003.links.new(mix_014_1.outputs[0], group_output_6.inputs[0])
        #group_1.2 -> mix_003_1.Factor
        nodegroup_003.links.new(group_1.outputs[1], mix_003_1.inputs[0])
        #group_1.3 -> mix_004_1.Factor
        nodegroup_003.links.new(group_1.outputs[2], mix_004_1.inputs[0])
        #group_1.4 -> mix_007_1.Factor
        nodegroup_003.links.new(group_1.outputs[3], mix_007_1.inputs[0])
        #group_1.5 -> mix_005_1.Factor
        nodegroup_003.links.new(group_1.outputs[4], mix_005_1.inputs[0])
        #group_1.6 -> mix_006_1.Factor
        nodegroup_003.links.new(group_1.outputs[5], mix_006_1.inputs[0])
        #group_1.7 -> mix_010_1.Factor
        nodegroup_003.links.new(group_1.outputs[6], mix_010_1.inputs[0])
        #group_1.8 -> mix_008_1.Factor
        nodegroup_003.links.new(group_1.outputs[7], mix_008_1.inputs[0])
        #group_1.9 -> mix_009_1.Factor
        nodegroup_003.links.new(group_1.outputs[8], mix_009_1.inputs[0])
        #group_1.10 -> mix_013_1.Factor
        nodegroup_003.links.new(group_1.outputs[9], mix_013_1.inputs[0])
        #group_1.11 -> mix_011_1.Factor
        nodegroup_003.links.new(group_1.outputs[10], mix_011_1.inputs[0])
        #group_1.12 -> mix_012_1.Factor
        nodegroup_003.links.new(group_1.outputs[11], mix_012_1.inputs[0])
        #group_1.13 -> mix_014_1.Factor
        nodegroup_003.links.new(group_1.outputs[12], mix_014_1.inputs[0])
        #map_range_2.Result -> group_1.Value
        nodegroup_003.links.new(map_range_2.outputs[0], group_1.inputs[0])
        #reroute_3.Output -> math_048_2.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_048_2.inputs[0])
        #reroute_3.Output -> math_048_2.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_048_2.inputs[1])
        #reroute_3.Output -> math_049_2.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_049_2.inputs[0])
        #reroute_3.Output -> math_049_2.Value
        nodegroup_003.links.new(reroute_3.outputs[0], math_049_2.inputs[1])
        #group_input_6.Selector -> map_range_2.Value
        nodegroup_003.links.new(group_input_6.outputs[0], map_range_2.inputs[0])
        return nodegroup_003

    nodegroup_003 = nodegroup_003_node_group()

    #initialize Basic Shading node group
    def basic_shading_node_group():

        existing = bpy.data.node_groups.get("Basic Shading")
        if existing is not None:
            return existing
        basic_shading = bpy.data.node_groups.new(type='ShaderNodeTree', name="Basic Shading")

        #initialize basic_shading nodes
        #node Frame.002
        frame_002_2 = basic_shading.nodes.new("NodeFrame")
        frame_002_2.label = "Complete Diffuse to output"
        frame_002_2.name = "Frame.002"
        frame_002_2.label_size = 20
        frame_002_2.shrink = True

        #node Frame
        frame_2 = basic_shading.nodes.new("NodeFrame")
        frame_2.label = "Diffuse texture with details"
        frame_2.name = "Frame"
        frame_2.label_size = 20
        frame_2.shrink = True

        #node Frame.006
        frame_006_2 = basic_shading.nodes.new("NodeFrame")
        frame_006_2.label = "Complete normal map to output"
        frame_006_2.name = "Frame.006"
        frame_006_2.label_size = 20
        frame_006_2.shrink = True

        #node Frame.007
        frame_007_2 = basic_shading.nodes.new("NodeFrame")
        frame_007_2.label = "make bump twice as contrast"
        frame_007_2.name = "Frame.007"
        frame_007_2.label_size = 20
        frame_007_2.shrink = True

        #node Frame.010
        frame_010_2 = basic_shading.nodes.new("NodeFrame")
        frame_010_2.label = "Dummy bump"
        frame_010_2.name = "Frame.010"
        frame_010_2.label_size = 20
        frame_010_2.shrink = True

        #node Frame.001
        frame_001_2 = basic_shading.nodes.new("NodeFrame")
        frame_001_2.label = "Normal map texture"
        frame_001_2.name = "Frame.001"
        frame_001_2.label_size = 20
        frame_001_2.shrink = True

        #node Frame.008
        frame_008_3 = basic_shading.nodes.new("NodeFrame")
        frame_008_3.label = "Selector Bump type"
        frame_008_3.name = "Frame.008"
        frame_008_3.label_size = 20
        frame_008_3.shrink = True

        #node Frame.005
        frame_005_2 = basic_shading.nodes.new("NodeFrame")
        frame_005_2.label = "Complete gloss to output"
        frame_005_2.name = "Frame.005"
        frame_005_2.label_size = 20
        frame_005_2.shrink = True

        #node Frame.011
        frame_011_2 = basic_shading.nodes.new("NodeFrame")
        frame_011_2.label = "Complete Diffuse flat to output"
        frame_011_2.name = "Frame.011"
        frame_011_2.label_size = 20
        frame_011_2.shrink = True

        #node Frame.012
        frame_012_2 = basic_shading.nodes.new("NodeFrame")
        frame_012_2.label = "Diffuse texture with details"
        frame_012_2.name = "Frame.012"
        frame_012_2.label_size = 20
        frame_012_2.shrink = True

        #node Frame.009
        frame_009_2 = basic_shading.nodes.new("NodeFrame")
        frame_009_2.label = "Final shader"
        frame_009_2.name = "Frame.009"
        frame_009_2.label_size = 20
        frame_009_2.shrink = True

        #node Frame.003
        frame_003_2 = basic_shading.nodes.new("NodeFrame")
        frame_003_2.label = "Gloss with detail gloss"
        frame_003_2.name = "Frame.003"
        frame_003_2.label_size = 20
        frame_003_2.shrink = True

        #node Frame.004
        frame_004_2 = basic_shading.nodes.new("NodeFrame")
        frame_004_2.label = "Gloss with detail bump gloss"
        frame_004_2.name = "Frame.004"
        frame_004_2.label_size = 20
        frame_004_2.shrink = True

        #node Frame.013
        frame_013_2 = basic_shading.nodes.new("NodeFrame")
        frame_013_2.label = "Flat def_gloss"
        frame_013_2.name = "Frame.013"
        frame_013_2.label_size = 20
        frame_013_2.shrink = True

        #node Reroute.010
        reroute_010_2 = basic_shading.nodes.new("NodeReroute")
        reroute_010_2.name = "Reroute.010"
        #node Math.001
        math_001_2 = basic_shading.nodes.new("ShaderNodeMath")
        math_001_2.name = "Math.001"
        math_001_2.operation = 'MULTIPLY'
        math_001_2.use_clamp = False
        #Value_002
        math_001_2.inputs[2].default_value = 0.5

        #node Math
        math_2 = basic_shading.nodes.new("ShaderNodeMath")
        math_2.name = "Math"
        math_2.operation = 'MULTIPLY'
        math_2.use_clamp = False
        #Value_002
        math_2.inputs[2].default_value = 0.5

        #node Math.003
        math_003_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_003_5.name = "Math.003"
        math_003_5.operation = 'MULTIPLY'
        math_003_5.use_clamp = False
        #Value_001
        math_003_5.inputs[1].default_value = 2.0
        #Value_002
        math_003_5.inputs[2].default_value = 0.5

        #node Math.002
        math_002_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_002_5.name = "Math.002"
        math_002_5.operation = 'MULTIPLY'
        math_002_5.use_clamp = False
        #Value_002
        math_002_5.inputs[2].default_value = 0.5

        #node Math.004
        math_004_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_004_5.name = "Math.004"
        math_004_5.operation = 'MULTIPLY'
        math_004_5.use_clamp = False
        #Value_001
        math_004_5.inputs[1].default_value = 2.0
        #Value_002
        math_004_5.inputs[2].default_value = 0.5

        #node Math.005
        math_005_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_005_5.name = "Math.005"
        math_005_5.operation = 'MULTIPLY'
        math_005_5.use_clamp = False
        #Value_001
        math_005_5.inputs[1].default_value = 2.0
        #Value_002
        math_005_5.inputs[2].default_value = 0.5

        #node Combine Color
        combine_color_3 = basic_shading.nodes.new("ShaderNodeCombineColor")
        combine_color_3.name = "Combine Color"
        combine_color_3.mode = 'RGB'

        #node Separate Color
        separate_color = basic_shading.nodes.new("ShaderNodeSeparateColor")
        separate_color.name = "Separate Color"
        separate_color.mode = 'RGB'

        #node Separate Color.001
        separate_color_001_3 = basic_shading.nodes.new("ShaderNodeSeparateColor")
        separate_color_001_3.name = "Separate Color.001"
        separate_color_001_3.mode = 'RGB'

        #node Mix
        mix_2 = basic_shading.nodes.new("ShaderNodeMix")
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

        #node Reroute.026
        reroute_026 = basic_shading.nodes.new("NodeReroute")
        reroute_026.name = "Reroute.026"
        #node Reroute.030
        reroute_030 = basic_shading.nodes.new("NodeReroute")
        reroute_030.name = "Reroute.030"
        #node Reroute.025
        reroute_025 = basic_shading.nodes.new("NodeReroute")
        reroute_025.name = "Reroute.025"
        #node Group Input.001
        group_input_001 = basic_shading.nodes.new("NodeGroupInput")
        group_input_001.name = "Group Input.001"
        #basic_shading inputs
        #input 'RGB' Diffuse texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketColor', "'RGB' Diffuse texture", default_value=(1.0, 1.0, 1.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input 'A' Diffuse texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketFloat', "'A' Diffuse texture", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)

        #input Bump mode (1 - use, 2 - dummy, 3 - none)
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketInt', "Bump mode (1 - use, 2 - dummy, 3 - none)", default_value=1, min_value=1, max_value=3, attribute_domain='POINT')

        #input 'RGB' _bump texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketColor', "'RGB' _bump texture", default_value=(0.010959045961499214, 1.0, 0.20863713324069977, 1.0), attribute_domain='POINT', hide_value=True)

        #input 'A' _bump texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketFloat', "'A' _bump texture", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)

        #input 'RGB' _bump# texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketColor', "'RGB' _bump# texture", default_value=(0.5, 0.5, 0.5, 1.0), attribute_domain='POINT', hide_value=True)

        #input Invert 'Y' axis normal map
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketInt', "Invert 'Y' axis normal map", default_value=1, min_value=0, max_value=1, attribute_domain='POINT')

        #input Gloss remap type (1-14)
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketInt', "Gloss remap type (1-14)", default_value=1, min_value=1, max_value=14, attribute_domain='POINT')

        #input Use Detail maps
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketInt', "Use Detail maps", default_value=0, min_value=0, max_value=1, attribute_domain='POINT')

        #input 'RGB' Detail texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketColor', "'RGB' Detail texture", default_value=(1.0, 1.0, 1.0, 1.0), attribute_domain='POINT', hide_value=True)

        #input 'A' Detail texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketFloat', "'A' Detail texture", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)

        #input Use Detail bump
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketInt', "Use Detail bump", default_value=0, min_value=0, max_value=1, attribute_domain='POINT')

        #input 'RGB' detail _bump texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketColor', "'RGB' detail _bump texture", default_value=(0.010959045961499214, 1.0, 0.20863713324069977, 1.0), attribute_domain='POINT', hide_value=True)

        #input 'A' detail _bump texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketFloat', "'A' detail _bump texture", default_value=1.0, min_value=0.0, max_value=1.0, attribute_domain='POINT', hide_value=True)

        #input 'RGB' detail _bump# texture
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketColor', "'RGB' detail _bump# texture", default_value=(0.5, 0.5, 0.5, 1.0), attribute_domain='POINT', hide_value=True)

        #input Invert 'Y' axis normal map
        compat.new_group_socket(basic_shading, 'INPUT', 'NodeSocketInt', "Invert 'Y' axis normal map", default_value=1, min_value=0, max_value=1, attribute_domain='POINT')


        compat.hide_socket(group_input_001.outputs, 1)
        compat.hide_socket(group_input_001.outputs, 2)
        compat.hide_socket(group_input_001.outputs, 3)
        compat.hide_socket(group_input_001.outputs, 4)
        compat.hide_socket(group_input_001.outputs, 5)
        compat.hide_socket(group_input_001.outputs, 6)
        compat.hide_socket(group_input_001.outputs, 7)
        compat.hide_socket(group_input_001.outputs, 8)
        compat.hide_socket(group_input_001.outputs, 10)
        compat.hide_socket(group_input_001.outputs, 11)
        compat.hide_socket(group_input_001.outputs, 12)
        compat.hide_socket(group_input_001.outputs, 13)
        compat.hide_socket(group_input_001.outputs, 14)
        compat.hide_socket(group_input_001.outputs, 15)
        compat.hide_socket(group_input_001.outputs, 16)

        #node Group Input.004
        group_input_004 = basic_shading.nodes.new("NodeGroupInput")
        group_input_004.name = "Group Input.004"
        compat.hide_socket(group_input_004.outputs, 1)
        compat.hide_socket(group_input_004.outputs, 2)
        compat.hide_socket(group_input_004.outputs, 3)
        compat.hide_socket(group_input_004.outputs, 4)
        compat.hide_socket(group_input_004.outputs, 5)
        compat.hide_socket(group_input_004.outputs, 6)
        compat.hide_socket(group_input_004.outputs, 7)
        compat.hide_socket(group_input_004.outputs, 8)
        compat.hide_socket(group_input_004.outputs, 9)
        compat.hide_socket(group_input_004.outputs, 10)
        compat.hide_socket(group_input_004.outputs, 11)
        compat.hide_socket(group_input_004.outputs, 12)
        compat.hide_socket(group_input_004.outputs, 13)
        compat.hide_socket(group_input_004.outputs, 14)
        compat.hide_socket(group_input_004.outputs, 15)
        compat.hide_socket(group_input_004.outputs, 16)

        #node Group Input.003
        group_input_003 = basic_shading.nodes.new("NodeGroupInput")
        group_input_003.name = "Group Input.003"
        compat.hide_socket(group_input_003.outputs, 0)
        compat.hide_socket(group_input_003.outputs, 1)
        compat.hide_socket(group_input_003.outputs, 2)
        compat.hide_socket(group_input_003.outputs, 3)
        compat.hide_socket(group_input_003.outputs, 4)
        compat.hide_socket(group_input_003.outputs, 5)
        compat.hide_socket(group_input_003.outputs, 6)
        compat.hide_socket(group_input_003.outputs, 7)
        compat.hide_socket(group_input_003.outputs, 9)
        compat.hide_socket(group_input_003.outputs, 10)
        compat.hide_socket(group_input_003.outputs, 11)
        compat.hide_socket(group_input_003.outputs, 12)
        compat.hide_socket(group_input_003.outputs, 13)
        compat.hide_socket(group_input_003.outputs, 14)
        compat.hide_socket(group_input_003.outputs, 15)
        compat.hide_socket(group_input_003.outputs, 16)

        #node Reroute.050
        reroute_050 = basic_shading.nodes.new("NodeReroute")
        reroute_050.name = "Reroute.050"
        #node Reroute.045
        reroute_045 = basic_shading.nodes.new("NodeReroute")
        reroute_045.name = "Reroute.045"
        #node Normal Map.004
        normal_map_004 = basic_shading.nodes.new("ShaderNodeNormalMap")
        normal_map_004.name = "Normal Map.004"
        normal_map_004.hide = True
        normal_map_004.space = 'TANGENT'
        normal_map_004.uv_map = ""
        #Strength
        normal_map_004.inputs[0].default_value = 1.0
        #Color
        normal_map_004.inputs[1].default_value = (0.5, 0.5, 1.0, 1.0)

        #node Reroute.044
        reroute_044 = basic_shading.nodes.new("NodeReroute")
        reroute_044.name = "Reroute.044"
        #node Reroute.042
        reroute_042 = basic_shading.nodes.new("NodeReroute")
        reroute_042.name = "Reroute.042"
        #node Reroute.003
        reroute_003_4 = basic_shading.nodes.new("NodeReroute")
        reroute_003_4.name = "Reroute.003"
        #node Reroute.043
        reroute_043 = basic_shading.nodes.new("NodeReroute")
        reroute_043.name = "Reroute.043"
        #node Reroute.041
        reroute_041 = basic_shading.nodes.new("NodeReroute")
        reroute_041.name = "Reroute.041"
        #node Math.014
        math_014_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_014_5.name = "Math.014"
        math_014_5.operation = 'ADD'
        math_014_5.use_clamp = False
        #Value_002
        math_014_5.inputs[2].default_value = 0.5

        #node Math.013
        math_013_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_013_5.name = "Math.013"
        math_013_5.operation = 'ADD'
        math_013_5.use_clamp = False
        #Value_002
        math_013_5.inputs[2].default_value = 0.5

        #node Math.015
        math_015_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_015_5.name = "Math.015"
        math_015_5.operation = 'ADD'
        math_015_5.use_clamp = False
        #Value_002
        math_015_5.inputs[2].default_value = 0.5

        #node Separate XYZ.001
        separate_xyz_001 = basic_shading.nodes.new("ShaderNodeSeparateXYZ")
        separate_xyz_001.label = "Separate XYZ detail"
        separate_xyz_001.name = "Separate XYZ.001"

        #node Separate XYZ
        separate_xyz = basic_shading.nodes.new("ShaderNodeSeparateXYZ")
        separate_xyz.label = "Separate XYZ base"
        separate_xyz.name = "Separate XYZ"

        #node Normal Map.002
        normal_map_002 = basic_shading.nodes.new("ShaderNodeNormalMap")
        normal_map_002.name = "Normal Map.002"
        normal_map_002.space = 'TANGENT'
        normal_map_002.uv_map = ""
        #Strength
        normal_map_002.inputs[0].default_value = 1.0

        #node Combine XYZ
        combine_xyz = basic_shading.nodes.new("ShaderNodeCombineXYZ")
        combine_xyz.name = "Combine XYZ"

        #node Math.017
        math_017_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_017_5.name = "Math.017"
        math_017_5.operation = 'GREATER_THAN'
        math_017_5.use_clamp = False
        #Value_001
        math_017_5.inputs[1].default_value = 1.899999976158142
        #Value_002
        math_017_5.inputs[2].default_value = 0.5

        #node Math.016
        math_016_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_016_5.name = "Math.016"
        math_016_5.operation = 'ADD'
        math_016_5.use_clamp = False
        #Value_002
        math_016_5.inputs[2].default_value = 0.5

        #node Mix.003
        mix_003_2 = basic_shading.nodes.new("ShaderNodeMix")
        mix_003_2.name = "Mix.003"
        mix_003_2.blend_type = 'MIX'
        mix_003_2.clamp_factor = True
        mix_003_2.clamp_result = False
        mix_003_2.data_type = 'VECTOR'
        mix_003_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_003_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_003_2.inputs[2].default_value = 0.0
        #B_Float
        mix_003_2.inputs[3].default_value = 0.0
        #A_Color
        mix_003_2.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_003_2.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Math.018
        math_018_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_018_5.name = "Math.018"
        math_018_5.operation = 'MULTIPLY'
        math_018_5.use_clamp = False
        #Value_001
        math_018_5.inputs[1].default_value = 0.5
        #Value_002
        math_018_5.inputs[2].default_value = 0.5

        #node Separate XYZ.002
        separate_xyz_002 = basic_shading.nodes.new("ShaderNodeSeparateXYZ")
        separate_xyz_002.name = "Separate XYZ.002"

        #node Normal Map
        normal_map = basic_shading.nodes.new("ShaderNodeNormalMap")
        normal_map.name = "Normal Map"
        normal_map.space = 'TANGENT'
        normal_map.uv_map = ""
        #Strength
        normal_map.inputs[0].default_value = 1.0

        #node Normal Map.003
        normal_map_003 = basic_shading.nodes.new("ShaderNodeNormalMap")
        normal_map_003.name = "Normal Map.003"
        normal_map_003.space = 'TANGENT'
        normal_map_003.uv_map = ""
        #Strength
        normal_map_003.inputs[0].default_value = 1.0

        #node Group Input.008
        group_input_008 = basic_shading.nodes.new("NodeGroupInput")
        group_input_008.name = "Group Input.008"
        compat.hide_socket(group_input_008.outputs, 0)
        compat.hide_socket(group_input_008.outputs, 1)
        compat.hide_socket(group_input_008.outputs, 2)
        compat.hide_socket(group_input_008.outputs, 3)
        compat.hide_socket(group_input_008.outputs, 4)
        compat.hide_socket(group_input_008.outputs, 5)
        compat.hide_socket(group_input_008.outputs, 6)
        compat.hide_socket(group_input_008.outputs, 7)
        compat.hide_socket(group_input_008.outputs, 9)
        compat.hide_socket(group_input_008.outputs, 10)
        compat.hide_socket(group_input_008.outputs, 12)
        compat.hide_socket(group_input_008.outputs, 13)
        compat.hide_socket(group_input_008.outputs, 14)
        compat.hide_socket(group_input_008.outputs, 15)
        compat.hide_socket(group_input_008.outputs, 16)

        #node Reroute.005
        reroute_005_2 = basic_shading.nodes.new("NodeReroute")
        reroute_005_2.name = "Reroute.005"
        #node Reroute.002
        reroute_002_5 = basic_shading.nodes.new("NodeReroute")
        reroute_002_5.name = "Reroute.002"
        #node Reroute.021
        reroute_021 = basic_shading.nodes.new("NodeReroute")
        reroute_021.name = "Reroute.021"
        #node Reroute.018
        reroute_018_2 = basic_shading.nodes.new("NodeReroute")
        reroute_018_2.name = "Reroute.018"
        #node Reroute.033
        reroute_033 = basic_shading.nodes.new("NodeReroute")
        reroute_033.name = "Reroute.033"
        #node Mix.004
        mix_004_2 = basic_shading.nodes.new("ShaderNodeMix")
        mix_004_2.name = "Mix.004"
        mix_004_2.blend_type = 'MIX'
        mix_004_2.clamp_factor = True
        mix_004_2.clamp_result = False
        mix_004_2.data_type = 'VECTOR'
        mix_004_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_004_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_004_2.inputs[2].default_value = 0.0
        #B_Float
        mix_004_2.inputs[3].default_value = 0.0
        #A_Color
        mix_004_2.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_004_2.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Reroute.034
        reroute_034 = basic_shading.nodes.new("NodeReroute")
        reroute_034.name = "Reroute.034"
        #node Group.006
        group_006 = basic_shading.nodes.new("ShaderNodeGroup")
        group_006.label = "Restore NormalMap and Gloss from ed_dummy_bump textures"
        group_006.name = "Group.006"
        group_006.node_tree = restorenmapandglossfromed_dummy_dumptextures

        #node Image Texture
        image_texture = basic_shading.nodes.new("ShaderNodeTexImage")
        image_texture.name = "Image Texture"
        image_texture.hide = True
        image_texture.extension = 'REPEAT'
        #load image ed_dummy_bump.targa
        image_texture.image = compat.load_bundled_image('ed_dummy_bump.tga', colorspace='Non-Color', alpha_mode='STRAIGHT')
        compat.setup_image_node_defaults(image_texture)

        #node Image Texture.001
        image_texture_001 = basic_shading.nodes.new("ShaderNodeTexImage")
        image_texture_001.name = "Image Texture.001"
        image_texture_001.hide = True
        image_texture_001.extension = 'REPEAT'
        #load image ed_dummy_bump#.targa
        image_texture_001.image = compat.load_bundled_image('ed_dummy_bump#.tga', colorspace='Non-Color', alpha_mode='STRAIGHT')
        compat.setup_image_node_defaults(image_texture_001)

        #node UV Map
        uv_map = basic_shading.nodes.new("ShaderNodeUVMap")
        uv_map.name = "UV Map"
        uv_map.hide = True
        uv_map.from_instancer = False
        uv_map.uv_map = ""

        #node Reroute.048
        reroute_048 = basic_shading.nodes.new("NodeReroute")
        reroute_048.name = "Reroute.048"
        #node Group.005
        group_005 = basic_shading.nodes.new("ShaderNodeGroup")
        group_005.label = "Restore NormalMap and Gloss from Detail _bump textures"
        group_005.name = "Group.005"
        group_005.node_tree = restorenmapandglossfromdetail_bumptextures_003

        #node Group.004
        group_004 = basic_shading.nodes.new("ShaderNodeGroup")
        group_004.label = "Restore NormalMap and Gloss from _bump textures"
        group_004.name = "Group.004"
        group_004.node_tree = restorenmapandglossfrom_bumptextures_003

        #node Group
        group_2 = basic_shading.nodes.new("ShaderNodeGroup")
        group_2.label = "Selector bump type"
        group_2.name = "Group"
        group_2.node_tree = nodegroup_035

        #node Group Input
        group_input_7 = basic_shading.nodes.new("NodeGroupInput")
        group_input_7.name = "Group Input"
        compat.hide_socket(group_input_7.outputs, 0)
        compat.hide_socket(group_input_7.outputs, 1)
        compat.hide_socket(group_input_7.outputs, 2)
        compat.hide_socket(group_input_7.outputs, 7)
        compat.hide_socket(group_input_7.outputs, 8)
        compat.hide_socket(group_input_7.outputs, 9)
        compat.hide_socket(group_input_7.outputs, 10)
        compat.hide_socket(group_input_7.outputs, 11)
        compat.hide_socket(group_input_7.outputs, 16)

        #node Group Input.009
        group_input_009 = basic_shading.nodes.new("NodeGroupInput")
        group_input_009.name = "Group Input.009"
        compat.hide_socket(group_input_009.outputs, 0)
        compat.hide_socket(group_input_009.outputs, 1)
        compat.hide_socket(group_input_009.outputs, 3)
        compat.hide_socket(group_input_009.outputs, 4)
        compat.hide_socket(group_input_009.outputs, 5)
        compat.hide_socket(group_input_009.outputs, 6)
        compat.hide_socket(group_input_009.outputs, 7)
        compat.hide_socket(group_input_009.outputs, 8)
        compat.hide_socket(group_input_009.outputs, 9)
        compat.hide_socket(group_input_009.outputs, 10)
        compat.hide_socket(group_input_009.outputs, 11)
        compat.hide_socket(group_input_009.outputs, 12)
        compat.hide_socket(group_input_009.outputs, 13)
        compat.hide_socket(group_input_009.outputs, 14)
        compat.hide_socket(group_input_009.outputs, 15)
        compat.hide_socket(group_input_009.outputs, 16)

        #node Reroute.007
        reroute_007_2 = basic_shading.nodes.new("NodeReroute")
        reroute_007_2.name = "Reroute.007"
        #node Reroute.036
        reroute_036 = basic_shading.nodes.new("NodeReroute")
        reroute_036.name = "Reroute.036"
        #node Reroute.035
        reroute_035 = basic_shading.nodes.new("NodeReroute")
        reroute_035.name = "Reroute.035"
        #node Reroute.020
        reroute_020 = basic_shading.nodes.new("NodeReroute")
        reroute_020.name = "Reroute.020"
        #node Reroute.006
        reroute_006_2 = basic_shading.nodes.new("NodeReroute")
        reroute_006_2.name = "Reroute.006"
        #node Reroute.017
        reroute_017_2 = basic_shading.nodes.new("NodeReroute")
        reroute_017_2.name = "Reroute.017"
        #node Reroute.040
        reroute_040 = basic_shading.nodes.new("NodeReroute")
        reroute_040.name = "Reroute.040"
        #node Reroute.039
        reroute_039 = basic_shading.nodes.new("NodeReroute")
        reroute_039.name = "Reroute.039"
        #node Reroute.022
        reroute_022 = basic_shading.nodes.new("NodeReroute")
        reroute_022.name = "Reroute.022"
        #node Reroute.037
        reroute_037 = basic_shading.nodes.new("NodeReroute")
        reroute_037.name = "Reroute.037"
        #node Reroute.038
        reroute_038 = basic_shading.nodes.new("NodeReroute")
        reroute_038.name = "Reroute.038"
        #node Reroute.049
        reroute_049 = basic_shading.nodes.new("NodeReroute")
        reroute_049.name = "Reroute.049"
        #node Reroute.047
        reroute_047 = basic_shading.nodes.new("NodeReroute")
        reroute_047.name = "Reroute.047"
        #node Reroute.046
        reroute_046 = basic_shading.nodes.new("NodeReroute")
        reroute_046.name = "Reroute.046"
        #node Mix.009
        mix_009_2 = basic_shading.nodes.new("ShaderNodeMix")
        mix_009_2.name = "Mix.009"
        mix_009_2.blend_type = 'MIX'
        mix_009_2.clamp_factor = True
        mix_009_2.clamp_result = False
        mix_009_2.data_type = 'FLOAT'
        mix_009_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_009_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_009_2.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_009_2.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_009_2.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_009_2.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Reroute.029
        reroute_029 = basic_shading.nodes.new("NodeReroute")
        reroute_029.name = "Reroute.029"
        #node Group Output
        group_output_7 = basic_shading.nodes.new("NodeGroupOutput")
        group_output_7.name = "Group Output"
        group_output_7.is_active_output = True
        #basic_shading outputs
        #output To Surface
        compat.new_group_socket(basic_shading, 'OUTPUT', 'NodeSocketShader', "To Surface", attribute_domain='POINT')



        #node Math.021
        math_021_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_021_5.name = "Math.021"
        math_021_5.operation = 'MULTIPLY'
        math_021_5.use_clamp = False
        #Value_001
        math_021_5.inputs[1].default_value = 2.0
        #Value_002
        math_021_5.inputs[2].default_value = 0.5

        #node Math.020
        math_020_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_020_5.name = "Math.020"
        math_020_5.operation = 'MULTIPLY'
        math_020_5.use_clamp = False
        #Value_001
        math_020_5.inputs[1].default_value = 2.0
        #Value_002
        math_020_5.inputs[2].default_value = 0.5

        #node Math.019
        math_019_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_019_5.name = "Math.019"
        math_019_5.operation = 'MULTIPLY'
        math_019_5.use_clamp = False
        #Value_001
        math_019_5.inputs[1].default_value = 2.0
        #Value_002
        math_019_5.inputs[2].default_value = 0.5

        #node Separate Color.004
        separate_color_004 = basic_shading.nodes.new("ShaderNodeSeparateColor")
        separate_color_004.name = "Separate Color.004"
        separate_color_004.mode = 'RGB'

        #node Math.024
        math_024_2 = basic_shading.nodes.new("ShaderNodeMath")
        math_024_2.name = "Math.024"
        math_024_2.operation = 'MULTIPLY'
        math_024_2.use_clamp = False
        #Value_002
        math_024_2.inputs[2].default_value = 0.5

        #node Math.022
        math_022_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_022_5.name = "Math.022"
        math_022_5.operation = 'MULTIPLY'
        math_022_5.use_clamp = False
        #Value_002
        math_022_5.inputs[2].default_value = 0.5

        #node Math.023
        math_023_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_023_5.name = "Math.023"
        math_023_5.operation = 'MULTIPLY'
        math_023_5.use_clamp = False
        #Value_002
        math_023_5.inputs[2].default_value = 0.5

        #node Combine Color.001
        combine_color_001_3 = basic_shading.nodes.new("ShaderNodeCombineColor")
        combine_color_001_3.name = "Combine Color.001"
        combine_color_001_3.mode = 'RGB'

        #node Separate Color.003
        separate_color_003_3 = basic_shading.nodes.new("ShaderNodeSeparateColor")
        separate_color_003_3.name = "Separate Color.003"
        separate_color_003_3.mode = 'RGB'

        #node Group Input.011
        group_input_011 = basic_shading.nodes.new("NodeGroupInput")
        group_input_011.name = "Group Input.011"
        compat.hide_socket(group_input_011.outputs, 0)
        compat.hide_socket(group_input_011.outputs, 1)
        compat.hide_socket(group_input_011.outputs, 2)
        compat.hide_socket(group_input_011.outputs, 3)
        compat.hide_socket(group_input_011.outputs, 4)
        compat.hide_socket(group_input_011.outputs, 5)
        compat.hide_socket(group_input_011.outputs, 6)
        compat.hide_socket(group_input_011.outputs, 9)
        compat.hide_socket(group_input_011.outputs, 10)
        compat.hide_socket(group_input_011.outputs, 11)
        compat.hide_socket(group_input_011.outputs, 12)
        compat.hide_socket(group_input_011.outputs, 13)
        compat.hide_socket(group_input_011.outputs, 14)
        compat.hide_socket(group_input_011.outputs, 15)
        compat.hide_socket(group_input_011.outputs, 16)

        #node Group Input.012
        group_input_012 = basic_shading.nodes.new("NodeGroupInput")
        group_input_012.name = "Group Input.012"
        compat.hide_socket(group_input_012.outputs, 1)
        compat.hide_socket(group_input_012.outputs, 2)
        compat.hide_socket(group_input_012.outputs, 3)
        compat.hide_socket(group_input_012.outputs, 4)
        compat.hide_socket(group_input_012.outputs, 5)
        compat.hide_socket(group_input_012.outputs, 6)
        compat.hide_socket(group_input_012.outputs, 8)
        compat.hide_socket(group_input_012.outputs, 9)
        compat.hide_socket(group_input_012.outputs, 10)
        compat.hide_socket(group_input_012.outputs, 11)
        compat.hide_socket(group_input_012.outputs, 12)
        compat.hide_socket(group_input_012.outputs, 13)
        compat.hide_socket(group_input_012.outputs, 14)
        compat.hide_socket(group_input_012.outputs, 15)
        compat.hide_socket(group_input_012.outputs, 16)

        #node Mix.008
        mix_008_2 = basic_shading.nodes.new("ShaderNodeMix")
        mix_008_2.name = "Mix.008"
        mix_008_2.blend_type = 'MIX'
        mix_008_2.clamp_factor = True
        mix_008_2.clamp_result = False
        mix_008_2.data_type = 'RGBA'
        mix_008_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_008_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_008_2.inputs[2].default_value = 0.0
        #B_Float
        mix_008_2.inputs[3].default_value = 0.0
        #A_Vector
        mix_008_2.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_008_2.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Reroute.008
        reroute_008_2 = basic_shading.nodes.new("NodeReroute")
        reroute_008_2.name = "Reroute.008"
        #node Reroute.023
        reroute_023 = basic_shading.nodes.new("NodeReroute")
        reroute_023.name = "Reroute.023"
        #node Reroute.024
        reroute_024 = basic_shading.nodes.new("NodeReroute")
        reroute_024.name = "Reroute.024"
        #node Mix.007
        mix_007_2 = basic_shading.nodes.new("ShaderNodeMix")
        mix_007_2.name = "Mix.007"
        mix_007_2.blend_type = 'MIX'
        mix_007_2.clamp_factor = True
        mix_007_2.clamp_result = False
        mix_007_2.data_type = 'FLOAT'
        mix_007_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_007_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_007_2.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_007_2.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_007_2.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_007_2.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Mix.010
        mix_010_2 = basic_shading.nodes.new("ShaderNodeMix")
        mix_010_2.name = "Mix.010"
        mix_010_2.blend_type = 'MIX'
        mix_010_2.clamp_factor = True
        mix_010_2.clamp_result = False
        mix_010_2.data_type = 'RGBA'
        mix_010_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_010_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_010_2.inputs[2].default_value = 0.0
        #B_Float
        mix_010_2.inputs[3].default_value = 0.0
        #A_Vector
        mix_010_2.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_010_2.inputs[5].default_value = (0.0, 0.0, 0.0)

        #node Reroute.028
        reroute_028 = basic_shading.nodes.new("NodeReroute")
        reroute_028.name = "Reroute.028"
        #node Reroute.015
        reroute_015_2 = basic_shading.nodes.new("NodeReroute")
        reroute_015_2.name = "Reroute.015"
        #node Reroute.019
        reroute_019 = basic_shading.nodes.new("NodeReroute")
        reroute_019.name = "Reroute.019"
        #node Reroute.016
        reroute_016_2 = basic_shading.nodes.new("NodeReroute")
        reroute_016_2.name = "Reroute.016"
        #node Diffuse BSDF
        diffuse_bsdf = basic_shading.nodes.new("ShaderNodeBsdfDiffuse")
        diffuse_bsdf.name = "Diffuse BSDF"
        #Roughness
        diffuse_bsdf.inputs['Roughness'].default_value = 0.0
        #Weight

        #node Glossy BSDF
        glossy_bsdf = basic_shading.nodes.new("ShaderNodeBsdfGlossy")
        glossy_bsdf.name = "Glossy BSDF"
        glossy_bsdf.distribution = 'GGX'
        #Weight

        #node Add Shader
        add_shader = basic_shading.nodes.new("ShaderNodeAddShader")
        add_shader.name = "Add Shader"

        #node Transparent BSDF
        transparent_bsdf = basic_shading.nodes.new("ShaderNodeBsdfTransparent")
        transparent_bsdf.name = "Transparent BSDF"
        #Color
        transparent_bsdf.inputs['Color'].default_value = (1.0, 1.0, 1.0, 1.0)
        #Weight

        #node Mix Shader
        mix_shader = basic_shading.nodes.new("ShaderNodeMixShader")
        mix_shader.name = "Mix Shader"

        #node Reroute.031
        reroute_031 = basic_shading.nodes.new("NodeReroute")
        reroute_031.name = "Reroute.031"
        #node Group Input.002
        group_input_002 = basic_shading.nodes.new("NodeGroupInput")
        group_input_002.name = "Group Input.002"
        compat.hide_socket(group_input_002.outputs, 0)
        compat.hide_socket(group_input_002.outputs, 2)
        compat.hide_socket(group_input_002.outputs, 3)
        compat.hide_socket(group_input_002.outputs, 4)
        compat.hide_socket(group_input_002.outputs, 5)
        compat.hide_socket(group_input_002.outputs, 6)
        compat.hide_socket(group_input_002.outputs, 7)
        compat.hide_socket(group_input_002.outputs, 8)
        compat.hide_socket(group_input_002.outputs, 9)
        compat.hide_socket(group_input_002.outputs, 10)
        compat.hide_socket(group_input_002.outputs, 11)
        compat.hide_socket(group_input_002.outputs, 12)
        compat.hide_socket(group_input_002.outputs, 13)
        compat.hide_socket(group_input_002.outputs, 14)
        compat.hide_socket(group_input_002.outputs, 15)
        compat.hide_socket(group_input_002.outputs, 16)

        #node Group Input.010
        group_input_010 = basic_shading.nodes.new("NodeGroupInput")
        group_input_010.name = "Group Input.010"
        compat.hide_socket(group_input_010.outputs, 1)
        compat.hide_socket(group_input_010.outputs, 2)
        compat.hide_socket(group_input_010.outputs, 3)
        compat.hide_socket(group_input_010.outputs, 4)
        compat.hide_socket(group_input_010.outputs, 5)
        compat.hide_socket(group_input_010.outputs, 6)
        compat.hide_socket(group_input_010.outputs, 7)
        compat.hide_socket(group_input_010.outputs, 8)
        compat.hide_socket(group_input_010.outputs, 10)
        compat.hide_socket(group_input_010.outputs, 11)
        compat.hide_socket(group_input_010.outputs, 12)
        compat.hide_socket(group_input_010.outputs, 13)
        compat.hide_socket(group_input_010.outputs, 14)
        compat.hide_socket(group_input_010.outputs, 15)
        compat.hide_socket(group_input_010.outputs, 16)

        #node Reroute.013
        reroute_013_2 = basic_shading.nodes.new("NodeReroute")
        reroute_013_2.name = "Reroute.013"
        #node Group.001
        group_001 = basic_shading.nodes.new("ShaderNodeGroup")
        group_001.name = "Group.001"
        group_001.node_tree = nodegroup

        #node Combine XYZ.001
        combine_xyz_001 = basic_shading.nodes.new("ShaderNodeCombineXYZ")
        combine_xyz_001.name = "Combine XYZ.001"

        #node Reroute.051
        reroute_051 = basic_shading.nodes.new("NodeReroute")
        reroute_051.name = "Reroute.051"
        #node Group Input.007
        group_input_007 = basic_shading.nodes.new("NodeGroupInput")
        group_input_007.name = "Group Input.007"
        compat.hide_socket(group_input_007.outputs, 0)
        compat.hide_socket(group_input_007.outputs, 1)
        compat.hide_socket(group_input_007.outputs, 2)
        compat.hide_socket(group_input_007.outputs, 3)
        compat.hide_socket(group_input_007.outputs, 4)
        compat.hide_socket(group_input_007.outputs, 5)
        compat.hide_socket(group_input_007.outputs, 6)
        compat.hide_socket(group_input_007.outputs, 9)
        compat.hide_socket(group_input_007.outputs, 10)
        compat.hide_socket(group_input_007.outputs, 11)
        compat.hide_socket(group_input_007.outputs, 12)
        compat.hide_socket(group_input_007.outputs, 13)
        compat.hide_socket(group_input_007.outputs, 14)
        compat.hide_socket(group_input_007.outputs, 15)
        compat.hide_socket(group_input_007.outputs, 16)

        #node Mix.002
        mix_002_2 = basic_shading.nodes.new("ShaderNodeMix")
        mix_002_2.name = "Mix.002"
        mix_002_2.blend_type = 'MIX'
        mix_002_2.clamp_factor = False
        mix_002_2.clamp_result = False
        mix_002_2.data_type = 'FLOAT'
        mix_002_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_002_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Vector
        mix_002_2.inputs[4].default_value = (0.0, 0.0, 0.0)
        #B_Vector
        mix_002_2.inputs[5].default_value = (0.0, 0.0, 0.0)
        #A_Color
        mix_002_2.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_002_2.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Group Input.006
        group_input_006 = basic_shading.nodes.new("NodeGroupInput")
        group_input_006.name = "Group Input.006"
        compat.hide_socket(group_input_006.outputs, 0)
        compat.hide_socket(group_input_006.outputs, 1)
        compat.hide_socket(group_input_006.outputs, 2)
        compat.hide_socket(group_input_006.outputs, 3)
        compat.hide_socket(group_input_006.outputs, 4)
        compat.hide_socket(group_input_006.outputs, 5)
        compat.hide_socket(group_input_006.outputs, 6)
        compat.hide_socket(group_input_006.outputs, 7)
        compat.hide_socket(group_input_006.outputs, 8)
        compat.hide_socket(group_input_006.outputs, 9)
        compat.hide_socket(group_input_006.outputs, 10)
        compat.hide_socket(group_input_006.outputs, 12)
        compat.hide_socket(group_input_006.outputs, 13)
        compat.hide_socket(group_input_006.outputs, 14)
        compat.hide_socket(group_input_006.outputs, 15)
        compat.hide_socket(group_input_006.outputs, 16)

        #node Reroute.014
        reroute_014_2 = basic_shading.nodes.new("NodeReroute")
        reroute_014_2.name = "Reroute.014"
        #node Math.009
        math_009_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_009_5.name = "Math.009"
        math_009_5.operation = 'MULTIPLY'
        math_009_5.use_clamp = False
        #Value_001
        math_009_5.inputs[1].default_value = 2.0
        #Value_002
        math_009_5.inputs[2].default_value = 0.5

        #node Math.008
        math_008_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_008_5.name = "Math.008"
        math_008_5.operation = 'MULTIPLY'
        math_008_5.use_clamp = False
        #Value_002
        math_008_5.inputs[2].default_value = 0.5

        #node Group Input.005
        group_input_005 = basic_shading.nodes.new("NodeGroupInput")
        group_input_005.name = "Group Input.005"
        compat.hide_socket(group_input_005.outputs, 0)
        compat.hide_socket(group_input_005.outputs, 1)
        compat.hide_socket(group_input_005.outputs, 2)
        compat.hide_socket(group_input_005.outputs, 3)
        compat.hide_socket(group_input_005.outputs, 4)
        compat.hide_socket(group_input_005.outputs, 5)
        compat.hide_socket(group_input_005.outputs, 6)
        compat.hide_socket(group_input_005.outputs, 7)
        compat.hide_socket(group_input_005.outputs, 8)
        compat.hide_socket(group_input_005.outputs, 9)
        compat.hide_socket(group_input_005.outputs, 11)
        compat.hide_socket(group_input_005.outputs, 12)
        compat.hide_socket(group_input_005.outputs, 13)
        compat.hide_socket(group_input_005.outputs, 14)
        compat.hide_socket(group_input_005.outputs, 15)
        compat.hide_socket(group_input_005.outputs, 16)

        #node Reroute.012
        reroute_012_2 = basic_shading.nodes.new("NodeReroute")
        reroute_012_2.name = "Reroute.012"
        #node Reroute.011
        reroute_011_2 = basic_shading.nodes.new("NodeReroute")
        reroute_011_2.name = "Reroute.011"
        #node Mix.001
        mix_001_2 = basic_shading.nodes.new("ShaderNodeMix")
        mix_001_2.name = "Mix.001"
        mix_001_2.blend_type = 'MIX'
        mix_001_2.clamp_factor = False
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

        #node Math.012
        math_012_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_012_5.name = "Math.012"
        math_012_5.operation = 'MULTIPLY'
        math_012_5.use_clamp = False
        #Value_001
        math_012_5.inputs[1].default_value = 2.0
        #Value_002
        math_012_5.inputs[2].default_value = 0.5

        #node Math.011
        math_011_5 = basic_shading.nodes.new("ShaderNodeMath")
        math_011_5.name = "Math.011"
        math_011_5.operation = 'MULTIPLY'
        math_011_5.use_clamp = False
        #Value_002
        math_011_5.inputs[2].default_value = 0.5

        #node Reroute.001
        reroute_001_4 = basic_shading.nodes.new("NodeReroute")
        reroute_001_4.name = "Reroute.001"
        #node Reroute
        reroute_4 = basic_shading.nodes.new("NodeReroute")
        reroute_4.name = "Reroute"
        #node Reroute.004
        reroute_004_2 = basic_shading.nodes.new("NodeReroute")
        reroute_004_2.name = "Reroute.004"
        #node Reroute.009
        reroute_009_2 = basic_shading.nodes.new("NodeReroute")
        reroute_009_2.name = "Reroute.009"
        #node Reroute.027
        reroute_027 = basic_shading.nodes.new("NodeReroute")
        reroute_027.name = "Reroute.027"
        #node Reroute.032
        reroute_032 = basic_shading.nodes.new("NodeReroute")
        reroute_032.name = "Reroute.032"
        #node Mix.005
        mix_005_2 = basic_shading.nodes.new("ShaderNodeMix")
        mix_005_2.name = "Mix.005"
        mix_005_2.blend_type = 'MIX'
        mix_005_2.clamp_factor = True
        mix_005_2.clamp_result = False
        mix_005_2.data_type = 'VECTOR'
        mix_005_2.factor_mode = 'UNIFORM'
        #Factor_Vector
        mix_005_2.inputs[1].default_value = (0.5, 0.5, 0.5)
        #A_Float
        mix_005_2.inputs[2].default_value = 0.0
        #B_Float
        mix_005_2.inputs[3].default_value = 0.0
        #A_Color
        mix_005_2.inputs[6].default_value = (0.5, 0.5, 0.5, 1.0)
        #B_Color
        mix_005_2.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)

        #node Value
        value_3 = basic_shading.nodes.new("ShaderNodeValue")
        value_3.name = "Value"

        value_3.outputs[0].default_value = 0.00784313678741455
        #node Group Input.013
        group_input_013 = basic_shading.nodes.new("NodeGroupInput")
        group_input_013.name = "Group Input.013"
        compat.hide_socket(group_input_013.outputs, 0)
        compat.hide_socket(group_input_013.outputs, 1)
        compat.hide_socket(group_input_013.outputs, 2)
        compat.hide_socket(group_input_013.outputs, 3)
        compat.hide_socket(group_input_013.outputs, 4)
        compat.hide_socket(group_input_013.outputs, 5)
        compat.hide_socket(group_input_013.outputs, 6)
        compat.hide_socket(group_input_013.outputs, 8)
        compat.hide_socket(group_input_013.outputs, 9)
        compat.hide_socket(group_input_013.outputs, 10)
        compat.hide_socket(group_input_013.outputs, 11)
        compat.hide_socket(group_input_013.outputs, 12)
        compat.hide_socket(group_input_013.outputs, 13)
        compat.hide_socket(group_input_013.outputs, 14)
        compat.hide_socket(group_input_013.outputs, 15)
        compat.hide_socket(group_input_013.outputs, 16)

        #node Group.003
        group_003 = basic_shading.nodes.new("ShaderNodeGroup")
        group_003.name = "Group.003"
        group_003.node_tree = nodegroup_003

        #Set parents
        frame_2.parent = frame_002_2
        frame_007_2.parent = frame_006_2
        frame_012_2.parent = frame_011_2
        frame_003_2.parent = frame_005_2
        frame_004_2.parent = frame_005_2
        math_001_2.parent = frame_2
        math_2.parent = frame_2
        math_003_5.parent = frame_2
        math_002_5.parent = frame_2
        math_004_5.parent = frame_2
        math_005_5.parent = frame_2
        combine_color_3.parent = frame_2
        separate_color.parent = frame_2
        separate_color_001_3.parent = frame_2
        mix_2.parent = frame_002_2
        group_input_001.parent = frame_2
        group_input_004.parent = frame_002_2
        group_input_003.parent = frame_002_2
        reroute_042.parent = frame_006_2
        reroute_003_4.parent = frame_006_2
        reroute_043.parent = frame_006_2
        reroute_041.parent = frame_006_2
        math_014_5.parent = frame_006_2
        math_013_5.parent = frame_006_2
        math_015_5.parent = frame_006_2
        separate_xyz_001.parent = frame_006_2
        separate_xyz.parent = frame_006_2
        normal_map_002.parent = frame_006_2
        combine_xyz.parent = frame_006_2
        math_017_5.parent = frame_006_2
        math_016_5.parent = frame_006_2
        mix_003_2.parent = frame_006_2
        math_018_5.parent = frame_007_2
        separate_xyz_002.parent = frame_007_2
        normal_map.parent = frame_006_2
        normal_map_003.parent = frame_006_2
        group_input_008.parent = frame_006_2
        reroute_005_2.parent = frame_006_2
        reroute_002_5.parent = frame_006_2
        group_006.parent = frame_010_2
        image_texture.parent = frame_010_2
        image_texture_001.parent = frame_010_2
        uv_map.parent = frame_010_2
        group_005.parent = frame_001_2
        group_004.parent = frame_001_2
        group_2.parent = frame_008_3
        group_input_7.parent = frame_001_2
        group_input_009.parent = frame_008_3
        math_021_5.parent = frame_012_2
        math_020_5.parent = frame_012_2
        math_019_5.parent = frame_012_2
        separate_color_004.parent = frame_012_2
        math_024_2.parent = frame_012_2
        math_022_5.parent = frame_012_2
        math_023_5.parent = frame_012_2
        combine_color_001_3.parent = frame_012_2
        separate_color_003_3.parent = frame_012_2
        group_input_011.parent = frame_011_2
        group_input_012.parent = frame_011_2
        mix_008_2.parent = frame_011_2
        reroute_015_2.parent = frame_009_2
        reroute_019.parent = frame_009_2
        reroute_016_2.parent = frame_009_2
        diffuse_bsdf.parent = frame_009_2
        glossy_bsdf.parent = frame_009_2
        add_shader.parent = frame_009_2
        transparent_bsdf.parent = frame_009_2
        mix_shader.parent = frame_009_2
        group_input_002.parent = frame_009_2
        group_input_010.parent = frame_012_2
        reroute_013_2.parent = frame_005_2
        group_001.parent = frame_005_2
        combine_xyz_001.parent = frame_007_2
        reroute_051.parent = frame_005_2
        group_input_007.parent = frame_005_2
        mix_002_2.parent = frame_005_2
        group_input_006.parent = frame_005_2
        reroute_014_2.parent = frame_005_2
        math_009_5.parent = frame_003_2
        math_008_5.parent = frame_003_2
        group_input_005.parent = frame_003_2
        reroute_012_2.parent = frame_005_2
        reroute_011_2.parent = frame_005_2
        mix_001_2.parent = frame_005_2
        math_012_5.parent = frame_004_2
        math_011_5.parent = frame_004_2
        reroute_001_4.parent = frame_005_2
        reroute_4.parent = frame_005_2
        reroute_004_2.parent = frame_005_2
        value_3.parent = frame_013_2
        group_input_013.parent = frame_013_2
        group_003.parent = frame_013_2

        #Set locations
        frame_002_2.location = (1550.0, 520.0)
        frame_2.location = (190.0, 340.0)
        frame_006_2.location = (84.0, -258.0)
        frame_007_2.location = (-444.0, -22.0)
        frame_010_2.location = (-4360.0, -360.0)
        frame_001_2.location = (-1650.0, -660.0)
        frame_008_3.location = (-2330.0, -860.0)
        frame_005_2.location = (764.0, -280.0)
        frame_011_2.location = (1605.0, -100.0)
        frame_012_2.location = (195.3984375, 337.1236572265625)
        frame_009_2.location = (-72.0, 180.0)
        frame_003_2.location = (14.0, 0.0)
        frame_004_2.location = (24.0, -280.0)
        frame_013_2.location = (10.0, -30.0)
        reroute_010_2.location = (-160.0, -700.0)
        math_001_2.location = (-1020.0, 480.0)
        math_2.location = (-1020.0, 640.0)
        math_003_5.location = (-860.0, 320.0)
        math_002_5.location = (-1020.0, 320.0)
        math_004_5.location = (-860.0, 480.0)
        math_005_5.location = (-860.0, 640.0)
        combine_color_3.location = (-680.0, 560.0)
        separate_color.location = (-1200.0, 520.0)
        separate_color_001_3.location = (-1200.0, 360.0)
        mix_2.location = (-110.0, 1000.0)
        reroute_026.location = (300.0, 1600.0)
        reroute_030.location = (1620.0, 1480.0)
        reroute_025.location = (1640.0, 1600.0)
        group_input_001.location = (-1380.0, 360.0)
        group_input_004.location = (-290.0, 940.0)
        group_input_003.location = (-290.0, 1000.0)
        reroute_050.location = (1700.0, -740.0)
        reroute_045.location = (1700.0, -720.0)
        normal_map_004.location = (1380.0, -740.0)
        reroute_044.location = (1380.0, -720.0)
        reroute_042.location = (-446.0, -542.0)
        reroute_003_4.location = (-306.0, -542.0)
        reroute_043.location = (1186.0, -602.0)
        reroute_041.location = (-504.0, -622.0)
        math_014_5.location = (-444.0, -722.0)
        math_013_5.location = (-444.0, -562.0)
        math_015_5.location = (-444.0, -882.0)
        separate_xyz_001.location = (-624.0, -842.0)
        separate_xyz.location = (-624.0, -702.0)
        normal_map_002.location = (-804.0, -682.0)
        combine_xyz.location = (-84.0, -842.0)
        math_017_5.location = (96.0, -502.0)
        math_016_5.location = (-64.0, -502.0)
        mix_003_2.location = (336.0, -622.0)
        math_018_5.location = (1190.0, -640.0)
        separate_xyz_002.location = (970.0, -560.0)
        normal_map.location = (-84.0, -682.0)
        normal_map_003.location = (-804.0, -842.0)
        group_input_008.location = (-224.0, -502.0)
        reroute_005_2.location = (-944.0, -902.0)
        reroute_002_5.location = (-924.0, -622.0)
        reroute_021.location = (-1440.0, -1160.0)
        reroute_018_2.location = (-2280.0, -1160.0)
        reroute_033.location = (-2280.0, -880.0)
        mix_004_2.location = (-1120.0, -840.0)
        reroute_034.location = (-1420.0, -880.0)
        group_006.location = (2520.0, -580.0)
        image_texture.location = (2270.0, -680.0)
        image_texture_001.location = (2270.0, -720.0)
        uv_map.location = (2110.0, -700.0)
        reroute_048.location = (-1420.0, -900.0)
        group_005.location = (-1200.0, -360.0)
        group_004.location = (-1200.0, -140.0)
        group_2.location = (-760.0, 300.0)
        group_input_7.location = (-1600.0, -280.0)
        group_input_009.location = (-920.0, 300.0)
        reroute_007_2.location = (-1020.0, -700.0)
        reroute_036.location = (-2340.0, -700.0)
        reroute_035.location = (-2340.0, -660.0)
        reroute_020.location = (-1020.0, -680.0)
        reroute_006_2.location = (-1020.0, -660.0)
        reroute_017_2.location = (-2340.0, -640.0)
        reroute_040.location = (-1400.0, -640.0)
        reroute_039.location = (-1220.0, -640.0)
        reroute_022.location = (-1020.0, -640.0)
        reroute_037.location = (-2340.0, -620.0)
        reroute_038.location = (-1220.0, -620.0)
        reroute_049.location = (-1020.0, -620.0)
        reroute_047.location = (-180.0, -200.0)
        reroute_046.location = (-40.0, -200.0)
        mix_009_2.location = (-180.0, -220.0)
        reroute_029.location = (1620.0, 880.0)
        group_output_7.location = (3160.0, 340.0)
        math_021_5.location = (-1060.3984375, 302.8763427734375)
        math_020_5.location = (-1060.3984375, 462.8763427734375)
        math_019_5.location = (-1060.3984375, 622.8763427734375)
        separate_color_004.location = (-1060.3984375, 142.8763427734375)
        math_024_2.location = (-900.3984375, 622.8763427734375)
        math_022_5.location = (-900.3984375, 462.8763427734375)
        math_023_5.location = (-900.3984375, 302.8763427734375)
        combine_color_001_3.location = (-720.3984375, 542.8763427734375)
        separate_color_003_3.location = (-1220.3984375, 402.8763427734375)
        group_input_011.location = (-345.0, 1020.0)
        group_input_012.location = (-345.0, 960.0)
        mix_008_2.location = (-165.0, 1020.0)
        reroute_008_2.location = (1640.0, 300.0)
        reroute_023.location = (1660.0, 320.0)
        reroute_024.location = (1680.0, 340.0)
        mix_007_2.location = (2080.0, 260.0)
        mix_010_2.location = (2080.0, 500.0)
        reroute_028.location = (1920.0, 140.0)
        reroute_015_2.location = (2530.0, 60.0)
        reroute_019.location = (2530.0, 40.0)
        reroute_016_2.location = (2530.0, 20.0)
        diffuse_bsdf.location = (2692.0, 220.0)
        glossy_bsdf.location = (2692.0, 80.0)
        add_shader.location = (2872.0, 60.0)
        transparent_bsdf.location = (2872.0, 140.0)
        mix_shader.location = (3032.0, 160.0)
        reroute_031.location = (1560.0, 120.0)
        group_input_002.location = (2872.0, 200.0)
        group_input_010.location = (-1380.3984375, 302.8763427734375)
        reroute_013_2.location = (216.0, 160.0)
        group_001.location = (596.0, 360.0)
        combine_xyz_001.location = (1392.0, -540.0)
        reroute_051.location = (556.0, 300.0)
        group_input_007.location = (196.0, 340.0)
        mix_002_2.location = (396.0, 280.0)
        group_input_006.location = (76.0, 140.0)
        reroute_014_2.location = (76.0, 160.0)
        math_009_5.location = (-178.0, 140.0)
        math_008_5.location = (-338.0, 140.0)
        group_input_005.location = (-518.0, 0.0)
        reroute_012_2.location = (-404.0, 200.0)
        reroute_011_2.location = (16.0, 200.0)
        mix_001_2.location = (236.0, 100.0)
        math_012_5.location = (-168.0, 140.0)
        math_011_5.location = (-328.0, 140.0)
        reroute_001_4.location = (-404.0, -380.0)
        reroute_4.location = (-704.0, -380.0)
        reroute_004_2.location = (-684.0, 20.0)
        reroute_009_2.location = (40.0, -260.0)
        reroute_027.location = (20.0, 140.0)
        reroute_032.location = (300.0, 140.0)
        mix_005_2.location = (2080.0, 60.0)
        value_3.location = (1560.0, -30.0)
        group_input_013.location = (1560.0, 50.0)
        group_003.location = (1780.0, 70.0)

        #Set dimensions
        frame_002_2.width, frame_002_2.height = 1310.0, 614.0
        frame_2.width, frame_2.height = 900.0, 544.0
        frame_006_2.width, frame_006_2.height = 2206.0, 604.0
        frame_007_2.width, frame_007_2.height = 622.0, 324.0
        frame_010_2.width, frame_010_2.height = 836.85205078125, 241.0
        frame_001_2.width, frame_001_2.height = 831.1337890625, 483.0
        frame_008_3.width, frame_008_3.height = 360.0, 219.0
        frame_005_2.width, frame_005_2.height = 1508.0, 818.0
        frame_011_2.width, frame_011_2.height = 1250.0, 789.0
        frame_012_2.width, frame_012_2.height = 860.0, 699.0
        frame_009_2.width, frame_009_2.height = 710.0, 361.0
        frame_003_2.width, frame_003_2.height = 540.0, 262.0
        frame_004_2.width, frame_004_2.height = 360.0, 224.0
        frame_013_2.width, frame_013_2.height = 420.0, 250.0
        reroute_010_2.width, reroute_010_2.height = 16.0, 100.0
        math_001_2.width, math_001_2.height = 140.0, 100.0
        math_2.width, math_2.height = 140.0, 100.0
        math_003_5.width, math_003_5.height = 140.0, 100.0
        math_002_5.width, math_002_5.height = 140.0, 100.0
        math_004_5.width, math_004_5.height = 140.0, 100.0
        math_005_5.width, math_005_5.height = 140.0, 100.0
        combine_color_3.width, combine_color_3.height = 140.0, 100.0
        separate_color.width, separate_color.height = 140.0, 100.0
        separate_color_001_3.width, separate_color_001_3.height = 140.0, 100.0
        mix_2.width, mix_2.height = 140.0, 100.0
        reroute_026.width, reroute_026.height = 16.0, 100.0
        reroute_030.width, reroute_030.height = 16.0, 100.0
        reroute_025.width, reroute_025.height = 16.0, 100.0
        group_input_001.width, group_input_001.height = 140.0, 100.0
        group_input_004.width, group_input_004.height = 140.0, 100.0
        group_input_003.width, group_input_003.height = 140.0, 100.0
        reroute_050.width, reroute_050.height = 16.0, 100.0
        reroute_045.width, reroute_045.height = 16.0, 100.0
        normal_map_004.width, normal_map_004.height = 150.0, 100.0
        reroute_044.width, reroute_044.height = 16.0, 100.0
        reroute_042.width, reroute_042.height = 16.0, 100.0
        reroute_003_4.width, reroute_003_4.height = 16.0, 100.0
        reroute_043.width, reroute_043.height = 16.0, 100.0
        reroute_041.width, reroute_041.height = 16.0, 100.0
        math_014_5.width, math_014_5.height = 140.0, 100.0
        math_013_5.width, math_013_5.height = 140.0, 100.0
        math_015_5.width, math_015_5.height = 140.0, 100.0
        separate_xyz_001.width, separate_xyz_001.height = 140.0, 100.0
        separate_xyz.width, separate_xyz.height = 140.0, 100.0
        normal_map_002.width, normal_map_002.height = 150.0, 100.0
        combine_xyz.width, combine_xyz.height = 140.0, 100.0
        math_017_5.width, math_017_5.height = 140.0, 100.0
        math_016_5.width, math_016_5.height = 140.0, 100.0
        mix_003_2.width, mix_003_2.height = 140.0, 100.0
        math_018_5.width, math_018_5.height = 140.0, 100.0
        separate_xyz_002.width, separate_xyz_002.height = 140.0, 100.0
        normal_map.width, normal_map.height = 150.0, 100.0
        normal_map_003.width, normal_map_003.height = 150.0, 100.0
        group_input_008.width, group_input_008.height = 140.0, 100.0
        reroute_005_2.width, reroute_005_2.height = 16.0, 100.0
        reroute_002_5.width, reroute_002_5.height = 16.0, 100.0
        reroute_021.width, reroute_021.height = 16.0, 100.0
        reroute_018_2.width, reroute_018_2.height = 16.0, 100.0
        reroute_033.width, reroute_033.height = 16.0, 100.0
        mix_004_2.width, mix_004_2.height = 140.0, 100.0
        reroute_034.width, reroute_034.height = 16.0, 100.0
        group_006.width, group_006.height = 366.8521728515625, 100.0
        image_texture.width, image_texture.height = 240.0, 100.0
        image_texture_001.width, image_texture_001.height = 240.0, 100.0
        uv_map.width, uv_map.height = 150.0, 100.0
        reroute_048.width, reroute_048.height = 16.0, 100.0
        group_005.width, group_005.height = 371.1337890625, 100.0
        group_004.width, group_004.height = 366.8521728515625, 100.0
        group_2.width, group_2.height = 140.0, 100.0
        group_input_7.width, group_input_7.height = 215.2220458984375, 100.0
        group_input_009.width, group_input_009.height = 140.0, 100.0
        reroute_007_2.width, reroute_007_2.height = 16.0, 100.0
        reroute_036.width, reroute_036.height = 16.0, 100.0
        reroute_035.width, reroute_035.height = 16.0, 100.0
        reroute_020.width, reroute_020.height = 16.0, 100.0
        reroute_006_2.width, reroute_006_2.height = 16.0, 100.0
        reroute_017_2.width, reroute_017_2.height = 16.0, 100.0
        reroute_040.width, reroute_040.height = 16.0, 100.0
        reroute_039.width, reroute_039.height = 16.0, 100.0
        reroute_022.width, reroute_022.height = 16.0, 100.0
        reroute_037.width, reroute_037.height = 16.0, 100.0
        reroute_038.width, reroute_038.height = 16.0, 100.0
        reroute_049.width, reroute_049.height = 16.0, 100.0
        reroute_047.width, reroute_047.height = 16.0, 100.0
        reroute_046.width, reroute_046.height = 16.0, 100.0
        mix_009_2.width, mix_009_2.height = 140.0, 100.0
        reroute_029.width, reroute_029.height = 16.0, 100.0
        group_output_7.width, group_output_7.height = 140.0, 100.0
        math_021_5.width, math_021_5.height = 140.0, 100.0
        math_020_5.width, math_020_5.height = 140.0, 100.0
        math_019_5.width, math_019_5.height = 140.0, 100.0
        separate_color_004.width, separate_color_004.height = 140.0, 100.0
        math_024_2.width, math_024_2.height = 140.0, 100.0
        math_022_5.width, math_022_5.height = 140.0, 100.0
        math_023_5.width, math_023_5.height = 140.0, 100.0
        combine_color_001_3.width, combine_color_001_3.height = 140.0, 100.0
        separate_color_003_3.width, separate_color_003_3.height = 140.0, 100.0
        group_input_011.width, group_input_011.height = 140.0, 100.0
        group_input_012.width, group_input_012.height = 140.0, 100.0
        mix_008_2.width, mix_008_2.height = 140.0, 100.0
        reroute_008_2.width, reroute_008_2.height = 16.0, 100.0
        reroute_023.width, reroute_023.height = 16.0, 100.0
        reroute_024.width, reroute_024.height = 16.0, 100.0
        mix_007_2.width, mix_007_2.height = 140.0, 100.0
        mix_010_2.width, mix_010_2.height = 140.0, 100.0
        reroute_028.width, reroute_028.height = 16.0, 100.0
        reroute_015_2.width, reroute_015_2.height = 16.0, 100.0
        reroute_019.width, reroute_019.height = 16.0, 100.0
        reroute_016_2.width, reroute_016_2.height = 16.0, 100.0
        diffuse_bsdf.width, diffuse_bsdf.height = 150.0, 100.0
        glossy_bsdf.width, glossy_bsdf.height = 150.0, 100.0
        add_shader.width, add_shader.height = 140.0, 100.0
        transparent_bsdf.width, transparent_bsdf.height = 140.0, 100.0
        mix_shader.width, mix_shader.height = 140.0, 100.0
        reroute_031.width, reroute_031.height = 16.0, 100.0
        group_input_002.width, group_input_002.height = 140.0, 100.0
        group_input_010.width, group_input_010.height = 140.0, 100.0
        reroute_013_2.width, reroute_013_2.height = 16.0, 100.0
        group_001.width, group_001.height = 140.0, 100.0
        combine_xyz_001.width, combine_xyz_001.height = 140.0, 100.0
        reroute_051.width, reroute_051.height = 16.0, 100.0
        group_input_007.width, group_input_007.height = 140.0, 100.0
        mix_002_2.width, mix_002_2.height = 140.0, 100.0
        group_input_006.width, group_input_006.height = 140.0, 100.0
        reroute_014_2.width, reroute_014_2.height = 16.0, 100.0
        math_009_5.width, math_009_5.height = 140.0, 100.0
        math_008_5.width, math_008_5.height = 140.0, 100.0
        group_input_005.width, group_input_005.height = 140.0, 100.0
        reroute_012_2.width, reroute_012_2.height = 16.0, 100.0
        reroute_011_2.width, reroute_011_2.height = 16.0, 100.0
        mix_001_2.width, mix_001_2.height = 140.0, 100.0
        math_012_5.width, math_012_5.height = 140.0, 100.0
        math_011_5.width, math_011_5.height = 140.0, 100.0
        reroute_001_4.width, reroute_001_4.height = 16.0, 100.0
        reroute_4.width, reroute_4.height = 16.0, 100.0
        reroute_004_2.width, reroute_004_2.height = 16.0, 100.0
        reroute_009_2.width, reroute_009_2.height = 16.0, 100.0
        reroute_027.width, reroute_027.height = 16.0, 100.0
        reroute_032.width, reroute_032.height = 16.0, 100.0
        mix_005_2.width, mix_005_2.height = 140.0, 100.0
        value_3.width, value_3.height = 140.0, 100.0
        group_input_013.width, group_input_013.height = 140.0, 100.0
        group_003.width, group_003.height = 140.0, 100.0

        #initialize basic_shading links
        #diffuse_bsdf.BSDF -> add_shader.Shader
        basic_shading.links.new(diffuse_bsdf.outputs[0], add_shader.inputs[0])
        #glossy_bsdf.BSDF -> add_shader.Shader
        basic_shading.links.new(glossy_bsdf.outputs[0], add_shader.inputs[1])
        #group_input_7.'RGB' _bump texture -> group_004._bump texture
        basic_shading.links.new(group_input_7.outputs[3], group_004.inputs[0])
        #group_input_7.'A' _bump texture -> group_004.alpha from _bump
        basic_shading.links.new(group_input_7.outputs[4], group_004.inputs[1])
        #group_input_7.'RGB' _bump# texture -> group_004._bump# texture
        basic_shading.links.new(group_input_7.outputs[5], group_004.inputs[2])
        #group_input_7.Invert 'Y' axis normal map -> group_004.Convert Y normal
        basic_shading.links.new(group_input_7.outputs[6], group_004.inputs[3])
        #group_input_7.'RGB' detail _bump texture -> group_005._bump texture
        basic_shading.links.new(group_input_7.outputs[12], group_005.inputs[0])
        #group_input_7.'A' detail _bump texture -> group_005.alpha from _bump
        basic_shading.links.new(group_input_7.outputs[13], group_005.inputs[1])
        #group_input_7.'RGB' detail _bump# texture -> group_005._bump# texture
        basic_shading.links.new(group_input_7.outputs[14], group_005.inputs[2])
        #group_input_7.Invert 'Y' axis normal map -> group_005.Convert Y normal
        basic_shading.links.new(group_input_7.outputs[15], group_005.inputs[3])
        #group_input_001.'RGB' Diffuse texture -> separate_color.Color
        basic_shading.links.new(group_input_001.outputs[0], separate_color.inputs[0])
        #group_input_001.'RGB' Detail texture -> separate_color_001_3.Color
        basic_shading.links.new(group_input_001.outputs[9], separate_color_001_3.inputs[0])
        #separate_color.Red -> math_2.Value
        basic_shading.links.new(separate_color.outputs[0], math_2.inputs[0])
        #separate_color_001_3.Red -> math_2.Value
        basic_shading.links.new(separate_color_001_3.outputs[0], math_2.inputs[1])
        #separate_color.Green -> math_001_2.Value
        basic_shading.links.new(separate_color.outputs[1], math_001_2.inputs[0])
        #separate_color_001_3.Green -> math_001_2.Value
        basic_shading.links.new(separate_color_001_3.outputs[1], math_001_2.inputs[1])
        #separate_color.Blue -> math_002_5.Value
        basic_shading.links.new(separate_color.outputs[2], math_002_5.inputs[0])
        #separate_color_001_3.Blue -> math_002_5.Value
        basic_shading.links.new(separate_color_001_3.outputs[2], math_002_5.inputs[1])
        #math_2.Value -> math_005_5.Value
        basic_shading.links.new(math_2.outputs[0], math_005_5.inputs[0])
        #math_001_2.Value -> math_004_5.Value
        basic_shading.links.new(math_001_2.outputs[0], math_004_5.inputs[0])
        #math_002_5.Value -> math_003_5.Value
        basic_shading.links.new(math_002_5.outputs[0], math_003_5.inputs[0])
        #math_005_5.Value -> combine_color_3.Red
        basic_shading.links.new(math_005_5.outputs[0], combine_color_3.inputs[0])
        #math_004_5.Value -> combine_color_3.Green
        basic_shading.links.new(math_004_5.outputs[0], combine_color_3.inputs[1])
        #math_003_5.Value -> combine_color_3.Blue
        basic_shading.links.new(math_003_5.outputs[0], combine_color_3.inputs[2])
        #group_input_003.Use Detail maps -> mix_2.Factor
        basic_shading.links.new(group_input_003.outputs[8], mix_2.inputs[0])
        #combine_color_3.Color -> mix_2.B
        basic_shading.links.new(combine_color_3.outputs[0], mix_2.inputs[7])
        #group_input_004.'RGB' Diffuse texture -> mix_2.A
        basic_shading.links.new(group_input_004.outputs[0], mix_2.inputs[6])
        #group_input_005.'A' Detail texture -> math_008_5.Value
        basic_shading.links.new(group_input_005.outputs[10], math_008_5.inputs[1])
        #math_008_5.Value -> math_009_5.Value
        basic_shading.links.new(math_008_5.outputs[0], math_009_5.inputs[0])
        #math_011_5.Value -> math_012_5.Value
        basic_shading.links.new(math_011_5.outputs[0], math_012_5.inputs[0])
        #reroute_001_4.Output -> math_011_5.Value
        basic_shading.links.new(reroute_001_4.outputs[0], math_011_5.inputs[1])
        #reroute_4.Output -> reroute_001_4.Input
        basic_shading.links.new(reroute_4.outputs[0], reroute_001_4.inputs[0])
        #math_009_5.Value -> mix_001_2.A
        basic_shading.links.new(math_009_5.outputs[0], mix_001_2.inputs[2])
        #math_012_5.Value -> mix_001_2.B
        basic_shading.links.new(math_012_5.outputs[0], mix_001_2.inputs[3])
        #group_input_006.Use Detail bump -> mix_001_2.Factor
        basic_shading.links.new(group_input_006.outputs[11], mix_001_2.inputs[0])
        #group_input_007.Use Detail maps -> mix_002_2.Factor
        basic_shading.links.new(group_input_007.outputs[8], mix_002_2.inputs[0])
        #mix_001_2.Result -> mix_002_2.B
        basic_shading.links.new(mix_001_2.outputs[0], mix_002_2.inputs[3])
        #reroute_013_2.Output -> mix_002_2.A
        basic_shading.links.new(reroute_013_2.outputs[0], mix_002_2.inputs[2])
        #normal_map_003.Normal -> separate_xyz_001.Vector
        basic_shading.links.new(normal_map_003.outputs[0], separate_xyz_001.inputs[0])
        #separate_xyz.X -> math_013_5.Value
        basic_shading.links.new(separate_xyz.outputs[0], math_013_5.inputs[0])
        #separate_xyz_001.X -> math_013_5.Value
        basic_shading.links.new(separate_xyz_001.outputs[0], math_013_5.inputs[1])
        #separate_xyz.Y -> math_014_5.Value
        basic_shading.links.new(separate_xyz.outputs[1], math_014_5.inputs[0])
        #separate_xyz_001.Y -> math_014_5.Value
        basic_shading.links.new(separate_xyz_001.outputs[1], math_014_5.inputs[1])
        #separate_xyz.Z -> math_015_5.Value
        basic_shading.links.new(separate_xyz.outputs[2], math_015_5.inputs[0])
        #separate_xyz_001.Z -> math_015_5.Value
        basic_shading.links.new(separate_xyz_001.outputs[2], math_015_5.inputs[1])
        #math_013_5.Value -> combine_xyz.X
        basic_shading.links.new(math_013_5.outputs[0], combine_xyz.inputs[0])
        #math_014_5.Value -> combine_xyz.Y
        basic_shading.links.new(math_014_5.outputs[0], combine_xyz.inputs[1])
        #math_015_5.Value -> combine_xyz.Z
        basic_shading.links.new(math_015_5.outputs[0], combine_xyz.inputs[2])
        #reroute_003_4.Output -> normal_map.Color
        basic_shading.links.new(reroute_003_4.outputs[0], normal_map.inputs[1])
        #normal_map_002.Normal -> separate_xyz.Vector
        basic_shading.links.new(normal_map_002.outputs[0], separate_xyz.inputs[0])
        #reroute_021.Output -> reroute_005_2.Input
        basic_shading.links.new(reroute_021.outputs[0], reroute_005_2.inputs[0])
        #group_input_008.Use Detail maps -> math_016_5.Value
        basic_shading.links.new(group_input_008.outputs[8], math_016_5.inputs[0])
        #group_input_008.Use Detail bump -> math_016_5.Value
        basic_shading.links.new(group_input_008.outputs[11], math_016_5.inputs[1])
        #math_016_5.Value -> math_017_5.Value
        basic_shading.links.new(math_016_5.outputs[0], math_017_5.inputs[0])
        #math_017_5.Value -> mix_003_2.Factor
        basic_shading.links.new(math_017_5.outputs[0], mix_003_2.inputs[0])
        #normal_map.Normal -> mix_003_2.A
        basic_shading.links.new(normal_map.outputs[0], mix_003_2.inputs[4])
        #reroute_042.Output -> reroute_003_4.Input
        basic_shading.links.new(reroute_042.outputs[0], reroute_003_4.inputs[0])
        #mix_003_2.Result -> separate_xyz_002.Vector
        basic_shading.links.new(mix_003_2.outputs[1], separate_xyz_002.inputs[0])
        #separate_xyz_002.X -> combine_xyz_001.X
        basic_shading.links.new(separate_xyz_002.outputs[0], combine_xyz_001.inputs[0])
        #separate_xyz_002.Y -> combine_xyz_001.Y
        basic_shading.links.new(separate_xyz_002.outputs[1], combine_xyz_001.inputs[1])
        #separate_xyz_002.Z -> math_018_5.Value
        basic_shading.links.new(separate_xyz_002.outputs[2], math_018_5.inputs[0])
        #math_018_5.Value -> combine_xyz_001.Z
        basic_shading.links.new(math_018_5.outputs[0], combine_xyz_001.inputs[2])
        #reroute_002_5.Output -> normal_map_002.Color
        basic_shading.links.new(reroute_002_5.outputs[0], normal_map_002.inputs[1])
        #reroute_005_2.Output -> normal_map_003.Color
        basic_shading.links.new(reroute_005_2.outputs[0], normal_map_003.inputs[1])
        #combine_xyz.Vector -> mix_003_2.B
        basic_shading.links.new(combine_xyz.outputs[0], mix_003_2.inputs[5])
        #reroute_035.Output -> reroute_006_2.Input
        basic_shading.links.new(reroute_035.outputs[0], reroute_006_2.inputs[0])
        #reroute_036.Output -> reroute_007_2.Input
        basic_shading.links.new(reroute_036.outputs[0], reroute_007_2.inputs[0])
        #reroute_009_2.Output -> reroute_004_2.Input
        basic_shading.links.new(reroute_009_2.outputs[0], reroute_004_2.inputs[0])
        #reroute_010_2.Output -> reroute_4.Input
        basic_shading.links.new(reroute_010_2.outputs[0], reroute_4.inputs[0])
        #reroute_007_2.Output -> reroute_010_2.Input
        basic_shading.links.new(reroute_007_2.outputs[0], reroute_010_2.inputs[0])
        #reroute_012_2.Output -> reroute_011_2.Input
        basic_shading.links.new(reroute_012_2.outputs[0], reroute_011_2.inputs[0])
        #reroute_014_2.Output -> reroute_013_2.Input
        basic_shading.links.new(reroute_014_2.outputs[0], reroute_013_2.inputs[0])
        #reroute_011_2.Output -> reroute_014_2.Input
        basic_shading.links.new(reroute_011_2.outputs[0], reroute_014_2.inputs[0])
        #transparent_bsdf.BSDF -> mix_shader.Shader
        basic_shading.links.new(transparent_bsdf.outputs[0], mix_shader.inputs[1])
        #add_shader.Shader -> mix_shader.Shader
        basic_shading.links.new(add_shader.outputs[0], mix_shader.inputs[2])
        #mix_shader.Shader -> group_output_7.To Surface
        basic_shading.links.new(mix_shader.outputs[0], group_output_7.inputs[0])
        #group_input_002.'A' Diffuse texture -> mix_shader.Fac
        basic_shading.links.new(group_input_002.outputs[1], mix_shader.inputs[0])
        #image_texture.Color -> group_006._bump texture
        basic_shading.links.new(image_texture.outputs[0], group_006.inputs[0])
        #image_texture.Alpha -> group_006.alpha from _bump
        basic_shading.links.new(image_texture.outputs[1], group_006.inputs[1])
        #image_texture_001.Color -> group_006._bump# texture
        basic_shading.links.new(image_texture_001.outputs[0], group_006.inputs[2])
        #reroute_050.Output -> mix_005_2.B
        basic_shading.links.new(reroute_050.outputs[0], mix_005_2.inputs[5])
        #reroute_016_2.Output -> diffuse_bsdf.Normal
        basic_shading.links.new(reroute_016_2.outputs[0], diffuse_bsdf.inputs['Normal'])
        #reroute_019.Output -> glossy_bsdf.Roughness
        basic_shading.links.new(reroute_019.outputs[0], glossy_bsdf.inputs['Roughness'])
        #group_input_010.'RGB' Diffuse texture -> separate_color_003_3.Color
        basic_shading.links.new(group_input_010.outputs[0], separate_color_003_3.inputs[0])
        #group_input_010.'RGB' Detail texture -> separate_color_004.Color
        basic_shading.links.new(group_input_010.outputs[9], separate_color_004.inputs[0])
        #group_input_011.Use Detail maps -> mix_008_2.Factor
        basic_shading.links.new(group_input_011.outputs[8], mix_008_2.inputs[0])
        #combine_color_001_3.Color -> mix_008_2.B
        basic_shading.links.new(combine_color_001_3.outputs[0], mix_008_2.inputs[7])
        #group_input_012.'RGB' Diffuse texture -> mix_008_2.A
        basic_shading.links.new(group_input_012.outputs[0], mix_008_2.inputs[6])
        #group_input_009.Bump mode (1 - use, 2 - dummy, 3 - none) -> group_2.Value
        basic_shading.links.new(group_input_009.outputs[2], group_2.inputs[0])
        #separate_color_003_3.Red -> math_019_5.Value
        basic_shading.links.new(separate_color_003_3.outputs[0], math_019_5.inputs[0])
        #separate_color_003_3.Green -> math_020_5.Value
        basic_shading.links.new(separate_color_003_3.outputs[1], math_020_5.inputs[0])
        #separate_color_003_3.Blue -> math_021_5.Value
        basic_shading.links.new(separate_color_003_3.outputs[2], math_021_5.inputs[0])
        #separate_color_004.Red -> math_024_2.Value
        basic_shading.links.new(separate_color_004.outputs[0], math_024_2.inputs[1])
        #separate_color_004.Green -> math_022_5.Value
        basic_shading.links.new(separate_color_004.outputs[1], math_022_5.inputs[1])
        #separate_color_004.Blue -> math_023_5.Value
        basic_shading.links.new(separate_color_004.outputs[2], math_023_5.inputs[1])
        #math_019_5.Value -> math_024_2.Value
        basic_shading.links.new(math_019_5.outputs[0], math_024_2.inputs[0])
        #math_020_5.Value -> math_022_5.Value
        basic_shading.links.new(math_020_5.outputs[0], math_022_5.inputs[0])
        #math_021_5.Value -> math_023_5.Value
        basic_shading.links.new(math_021_5.outputs[0], math_023_5.inputs[0])
        #math_024_2.Value -> combine_color_001_3.Red
        basic_shading.links.new(math_024_2.outputs[0], combine_color_001_3.inputs[0])
        #math_022_5.Value -> combine_color_001_3.Green
        basic_shading.links.new(math_022_5.outputs[0], combine_color_001_3.inputs[1])
        #math_023_5.Value -> combine_color_001_3.Blue
        basic_shading.links.new(math_023_5.outputs[0], combine_color_001_3.inputs[2])
        #reroute_024.Output -> mix_010_2.Factor
        basic_shading.links.new(reroute_024.outputs[0], mix_010_2.inputs[0])
        #reroute_023.Output -> mix_010_2.A
        basic_shading.links.new(reroute_023.outputs[0], mix_010_2.inputs[6])
        #reroute_008_2.Output -> mix_010_2.B
        basic_shading.links.new(reroute_008_2.outputs[0], mix_010_2.inputs[7])
        #reroute_015_2.Output -> diffuse_bsdf.Color
        basic_shading.links.new(reroute_015_2.outputs[0], diffuse_bsdf.inputs['Color'])
        #mix_010_2.Result -> reroute_015_2.Input
        basic_shading.links.new(mix_010_2.outputs[2], reroute_015_2.inputs[0])
        #reroute_015_2.Output -> glossy_bsdf.Color
        basic_shading.links.new(reroute_015_2.outputs[0], glossy_bsdf.inputs['Color'])
        #mix_005_2.Result -> reroute_016_2.Input
        basic_shading.links.new(mix_005_2.outputs[1], reroute_016_2.inputs[0])
        #reroute_016_2.Output -> glossy_bsdf.Normal
        basic_shading.links.new(reroute_016_2.outputs[0], glossy_bsdf.inputs['Normal'])
        #mix_007_2.Result -> reroute_019.Input
        basic_shading.links.new(mix_007_2.outputs[0], reroute_019.inputs[0])
        #reroute_026.Output -> reroute_025.Input
        basic_shading.links.new(reroute_026.outputs[0], reroute_025.inputs[0])
        #reroute_032.Output -> reroute_028.Input
        basic_shading.links.new(reroute_032.outputs[0], reroute_028.inputs[0])
        #reroute_028.Output -> mix_005_2.Factor
        basic_shading.links.new(reroute_028.outputs[0], mix_005_2.inputs[0])
        #reroute_027.Output -> reroute_032.Input
        basic_shading.links.new(reroute_027.outputs[0], reroute_032.inputs[0])
        #reroute_028.Output -> mix_007_2.Factor
        basic_shading.links.new(reroute_028.outputs[0], mix_007_2.inputs[0])
        #reroute_045.Output -> mix_005_2.A
        basic_shading.links.new(reroute_045.outputs[0], mix_005_2.inputs[4])
        #group_2.Use: -> reroute_017_2.Input
        basic_shading.links.new(group_2.outputs[1], reroute_017_2.inputs[0])
        #mix_004_2.Result -> reroute_002_5.Input
        basic_shading.links.new(mix_004_2.outputs[1], reroute_002_5.inputs[0])
        #reroute_034.Output -> mix_004_2.A
        basic_shading.links.new(reroute_034.outputs[0], mix_004_2.inputs[4])
        #group_005.Normal Map Output -> reroute_018_2.Input
        basic_shading.links.new(group_005.outputs[1], reroute_018_2.inputs[0])
        #reroute_018_2.Output -> reroute_021.Input
        basic_shading.links.new(reroute_018_2.outputs[0], reroute_021.inputs[0])
        #group_004.Normal Map Output -> reroute_033.Input
        basic_shading.links.new(group_004.outputs[1], reroute_033.inputs[0])
        #reroute_033.Output -> reroute_034.Input
        basic_shading.links.new(reroute_033.outputs[0], reroute_034.inputs[0])
        #group_004.Gloss from _bump R -> reroute_035.Input
        basic_shading.links.new(group_004.outputs[0], reroute_035.inputs[0])
        #group_005.Gloss from _bump R -> reroute_036.Input
        basic_shading.links.new(group_005.outputs[0], reroute_036.inputs[0])
        #group_2.None -> reroute_037.Input
        basic_shading.links.new(group_2.outputs[2], reroute_037.inputs[0])
        #reroute_037.Output -> reroute_038.Input
        basic_shading.links.new(reroute_037.outputs[0], reroute_038.inputs[0])
        #reroute_040.Output -> reroute_039.Input
        basic_shading.links.new(reroute_040.outputs[0], reroute_039.inputs[0])
        #reroute_017_2.Output -> reroute_040.Input
        basic_shading.links.new(reroute_017_2.outputs[0], reroute_040.inputs[0])
        #reroute_040.Output -> mix_004_2.Factor
        basic_shading.links.new(reroute_040.outputs[0], mix_004_2.inputs[0])
        #reroute_002_5.Output -> reroute_041.Input
        basic_shading.links.new(reroute_002_5.outputs[0], reroute_041.inputs[0])
        #reroute_041.Output -> reroute_042.Input
        basic_shading.links.new(reroute_041.outputs[0], reroute_042.inputs[0])
        #combine_xyz_001.Vector -> reroute_043.Input
        basic_shading.links.new(combine_xyz_001.outputs[0], reroute_043.inputs[0])
        #reroute_043.Output -> reroute_044.Input
        basic_shading.links.new(reroute_043.outputs[0], reroute_044.inputs[0])
        #reroute_044.Output -> reroute_045.Input
        basic_shading.links.new(reroute_044.outputs[0], reroute_045.inputs[0])
        #reroute_020.Output -> mix_009_2.B
        basic_shading.links.new(reroute_020.outputs[0], mix_009_2.inputs[3])
        #reroute_006_2.Output -> mix_009_2.A
        basic_shading.links.new(reroute_006_2.outputs[0], mix_009_2.inputs[2])
        #reroute_031.Output -> mix_007_2.A
        basic_shading.links.new(reroute_031.outputs[0], mix_007_2.inputs[2])
        #reroute_022.Output -> mix_009_2.Factor
        basic_shading.links.new(reroute_022.outputs[0], mix_009_2.inputs[0])
        #reroute_039.Output -> reroute_022.Input
        basic_shading.links.new(reroute_039.outputs[0], reroute_022.inputs[0])
        #mix_009_2.Result -> reroute_009_2.Input
        basic_shading.links.new(mix_009_2.outputs[0], reroute_009_2.inputs[0])
        #reroute_046.Output -> reroute_027.Input
        basic_shading.links.new(reroute_046.outputs[0], reroute_027.inputs[0])
        #reroute_029.Output -> reroute_008_2.Input
        basic_shading.links.new(reroute_029.outputs[0], reroute_008_2.inputs[0])
        #reroute_030.Output -> reroute_023.Input
        basic_shading.links.new(reroute_030.outputs[0], reroute_023.inputs[0])
        #reroute_025.Output -> reroute_024.Input
        basic_shading.links.new(reroute_025.outputs[0], reroute_024.inputs[0])
        #mix_2.Result -> reroute_030.Input
        basic_shading.links.new(mix_2.outputs[2], reroute_030.inputs[0])
        #mix_008_2.Result -> reroute_029.Input
        basic_shading.links.new(mix_008_2.outputs[2], reroute_029.inputs[0])
        #group_001.Roughness -> reroute_031.Input
        basic_shading.links.new(group_001.outputs[0], reroute_031.inputs[0])
        #reroute_032.Output -> reroute_026.Input
        basic_shading.links.new(reroute_032.outputs[0], reroute_026.inputs[0])
        #reroute_047.Output -> reroute_046.Input
        basic_shading.links.new(reroute_047.outputs[0], reroute_046.inputs[0])
        #reroute_038.Output -> reroute_049.Input
        basic_shading.links.new(reroute_038.outputs[0], reroute_049.inputs[0])
        #reroute_049.Output -> reroute_047.Input
        basic_shading.links.new(reroute_049.outputs[0], reroute_047.inputs[0])
        #group_006.Normal Map Output -> reroute_048.Input
        basic_shading.links.new(group_006.outputs[1], reroute_048.inputs[0])
        #group_006.Gloss from _bump R -> reroute_020.Input
        basic_shading.links.new(group_006.outputs[0], reroute_020.inputs[0])
        #normal_map_004.Normal -> reroute_050.Input
        basic_shading.links.new(normal_map_004.outputs[0], reroute_050.inputs[0])
        #uv_map.UV -> image_texture.Vector
        basic_shading.links.new(uv_map.outputs[0], image_texture.inputs[0])
        #uv_map.UV -> image_texture_001.Vector
        basic_shading.links.new(uv_map.outputs[0], image_texture_001.inputs[0])
        #reroute_048.Output -> mix_004_2.B
        basic_shading.links.new(reroute_048.outputs[0], mix_004_2.inputs[5])
        #mix_002_2.Result -> group_001.Gloss
        basic_shading.links.new(mix_002_2.outputs[0], group_001.inputs[1])
        #reroute_051.Output -> group_001.Selector
        basic_shading.links.new(reroute_051.outputs[0], group_001.inputs[0])
        #group_input_007.Gloss remap type (1-14) -> reroute_051.Input
        basic_shading.links.new(group_input_007.outputs[7], reroute_051.inputs[0])
        #reroute_004_2.Output -> reroute_012_2.Input
        basic_shading.links.new(reroute_004_2.outputs[0], reroute_012_2.inputs[0])
        #reroute_004_2.Output -> math_008_5.Value
        basic_shading.links.new(reroute_004_2.outputs[0], math_008_5.inputs[0])
        #reroute_004_2.Output -> math_011_5.Value
        basic_shading.links.new(reroute_004_2.outputs[0], math_011_5.inputs[0])
        #value_3.Value -> group_003.Gloss
        basic_shading.links.new(value_3.outputs[0], group_003.inputs[1])
        #group_003.Roughness -> mix_007_2.B
        basic_shading.links.new(group_003.outputs[0], mix_007_2.inputs[3])
        #group_input_013.Gloss remap type (1-14) -> group_003.Selector
        basic_shading.links.new(group_input_013.outputs[7], group_003.inputs[0])
        return basic_shading

    basic_shading = basic_shading_node_group()
    return basic_shading
