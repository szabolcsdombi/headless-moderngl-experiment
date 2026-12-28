#version 330 core

uniform mat4 Mvp;

layout (location = 0) in vec3 in_vert;
layout (location = 1) in vec3 in_norm;
layout (location = 2) in vec2 in_text;

out vec3 v_vert;
out vec3 v_norm;
out vec2 v_text;

void main() {
	v_vert = in_vert;
	v_norm = in_norm;
	v_text = in_text;
	gl_Position = Mvp * vec4(v_vert, 1.0);
}
