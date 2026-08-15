#include <iostream>
#include <vector>

#include "unrelated_types.h"
#include "wrapper.h"

int main() {
	Electron electron;
	Proton proton;
	Neutron neutron;

	std::vector<ParticleWrap> particles;
	particles.emplace_back(&electron);
	particles.emplace_back(&proton);
	particles.emplace_back(&neutron);

	for (const auto& particle : particles) {
		std::cout << particle.name()
				  << " | mass=" << particle.mass()
				  << " | charge=" << particle.charge()
				  << '\n';
	}

	return 0;
}
