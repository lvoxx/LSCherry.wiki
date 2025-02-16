**OUTDATED, 1.1.0 WILL REPLACE**

The materials in Honkai Impact 3 consist of corresponding parts for each object:
- Body
- Hair
- Head
- Weapon
- Eyes
- Emoji
- Stigmata (Kiana back or something else ends with _back)

Among them, there are special textures:
- Lightmap: used for color logic such as color layering assignments, editing ramps, special masks for highlights, etc.
- Colormap: used for special color partitioning for emotional interactions.
- Faceramp: used for clean face ramps.

Due to the lack of synchronization among all HI assets, I suggest you to use additional default LSCherry nodes.

## 🤔 How Honkai Impact 3 materials (textures only) looks like <a name = "first_look"></a>
Elysia Maid:
![ảnh](https://github.com/lvoxx/LSCherry/assets/95278222/7b804d94-f22a-4c7f-a8d2-f2f59c816e89)

Vill-V:
![ảnh](https://github.com/lvoxx/LSCherry/assets/95278222/c5796f4f-93c1-4c88-a291-2207b2024307)

## 🚀 Getting Start (#getting_start)

![Screenshot 2024-04-14 142611](https://github.com/lvoxx/LSCherry/assets/95278222/abbf38db-2e10-44da-b518-f3f841737ecf)

1. Import your HI3 models.
2. Set background:
   * Set actual world color, value to  0. Or value under 0.4.
   * Set main Sun strength to 5
   * Set sub Sun child to main Sun and set the strength equal to 1/3 of the main Sun (Optional, if you really want SSS assign to the contact shadow).
3. Drag the Cherry object into your's world.
4. Set up the materials.

## ⚙️ Set up (#set_up)

### Hair material (#hair)

1. Search for "HI3: Build Hair Package" and "Toon Core" (if you're using Dot, search for "Toon Dot" instead).
2. Drag the Hair Base, Lightmap textures and Toon node to "HI3: Build Hair Package" connect to the corresponding socket.
3. Connect "Hair Ramp UV" to The Hair ramp texture Vector.
4. Connect ramp texture to "Shadow, SSS, Rim ligth, Custom Ramp" socket. If the Ramp texture provided includes an RGB format, connect all nodes as instructed. However, if you want to customize the color to your liking, do not connect to that socket.

<strong>Using ramp texture color</strong></br>
![Screenshot 2024-04-14 153239](https://github.com/lvoxx/LSCherry/assets/95278222/a1011df9-5816-469c-bad6-2228d6d3e8ab)

<strong>Custom color and using the ramp only</strong></br>
![Screenshot 2024-04-14 161304](https://github.com/lvoxx/LSCherry/assets/95278222/f321f115-506c-44ac-a079-596688b7b750)

_Note: SSS is disabled in Custom Ramp_

### Head material (#head)

1. Make An Axis call "Face Ramp".
2. Make 2 sub axis point (Fy - Point in the direction of the face, Fx - Point in the perpendicular direction of the face) and parent them to the "Face ramp" Axis.
Fx(0.01, 0, 0); Fy(0, -0.01, 0)

![Screenshot 2024-04-14 162042](https://github.com/lvoxx/LSCherry/assets/95278222/db7da720-bdfa-4d52-9b35-a77403562c5f)

3. Parent "Face ramp" to head bone.

![ảnh](https://github.com/lvoxx/LSCherry/assets/95278222/7df4184d-b26c-4ba0-bc8a-2dfa935e2441)

4. Assign "LSCherryProvider" geometry to the face object. Pick the corresponding object to geometry node;

![Screenshot 2024-04-14 163522](https://github.com/lvoxx/LSCherry/assets/95278222/4d845d19-2858-4ae2-a558-c8bacef83179)

5. Connect the corresponding textures to the sockets as shown in the show case below. Register the corresponding geometry attributes in the modifier.

### Body material (#body)

![Screenshot 2024-04-14 164522](https://github.com/lvoxx/LSCherry/assets/95278222/3d203729-ce2c-4be5-a47b-55886a3df92e)

1. Connect the corresponding textures to the sockets as shown in the show case below and assign the color you like.

![ảnh](https://github.com/lvoxx/LSCherry/assets/95278222/6923080f-653d-40fe-be47-8e5e057dcb34)

![ảnh](https://github.com/lvoxx/LSCherry/assets/95278222/98eaf1ed-ae5b-42d7-9284-967883b9b3d4)

2. Make an outline material, any where in the file. If you want to synchronize the outline, use the "Add Outline" node. If you want to assign a separate outline color for each part, use the "Add Outline From Lightmap" node.
Remember to change the shading mode.

![Screenshot 2024-04-14 175104](https://github.com/lvoxx/LSCherry/assets/95278222/140b84ce-6006-4e61-9bf3-10df06e9679d)

3. Assign Geo modify to the object and adjust the ratio and max thickess you want to.</br>
Example:
   * Ratio: 0.0009
   * Max Outline Thickness: 0.0008

![ảnh](https://github.com/lvoxx/LSCherry/assets/95278222/7a9b5658-d82f-4e2a-a996-aba1cc958101)

### Weapon material (#weapon)
No build-in yet.

## Known bugs (#known_bugs)
Unknown bug yet. Please report it to [repos's issues](https://github.com/lvoxx/LSCherry/issues).