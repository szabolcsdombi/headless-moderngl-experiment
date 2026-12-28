#version 330 core

uniform sampler2D Texture;

in vec3 v_vert;
in vec3 v_norm;
in vec2 v_text;

layout (location = 0) out vec4 f_color;

void main() {
	float lum = dot(normalize(v_norm), normalize(vec3(-140.0, -300.0, 350.0) - v_vert)) * 0.5 + 0.5;
	lum = lum * lum * lum * 2.0 + 0.05;
	vec3 color = pow(texture(Texture, v_text).rgb, vec3(2.2)) * lum;
	f_color = vec4(pow(color, vec3(1.0 / 2.2)), 1.0);
}
