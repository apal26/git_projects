#pragma once

#include <string_view>

class Electron {
public:
	double mass() const {
		return 9.1093837015e-31;
	}

	double charge() const {
		return -1.602176634e-19;
	}

	std::string_view name() const {
		return "Electron";
	}

	bool is_lepton() const {
		return true;
	}
};

class Proton {
public:
	double mass() const {
		return 1.67262192369e-27;
	}

	double charge() const {
		return 1.602176634e-19;
	}

	std::string_view name() const {
		return "Proton";
	}

	int quark_count() const {
		return 3;
	}
};

class Neutron {
public:
	double mass() const {
		return 1.67492749804e-27;
	}

	double charge() const {
		return 0.0;
	}

	std::string_view name() const {
		return "Neutron";
	}

	bool decays_in_free_space() const {
		return true;
	}
};
