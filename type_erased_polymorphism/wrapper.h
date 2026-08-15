#ifndef WRAPPER_H
#define WRAPPER_H

#include <memory>
#include <string_view>

#include "concept_and_model.h"

class ParticleWrap {
private:
    std::unique_ptr<Particle> particle;

public:
    template <typename T>
    explicit ParticleWrap(T* input)
        : particle(std::make_unique<ParticleModel<T>>(input)) {}

    ParticleWrap(const ParticleWrap&) = delete;
    ParticleWrap& operator=(const ParticleWrap&) = delete;

    ParticleWrap(ParticleWrap&&) noexcept = default;
    ParticleWrap& operator=(ParticleWrap&&) noexcept = default;
    ~ParticleWrap() = default;

    double mass() const {
        return particle->mass();
    }

    double charge() const {
        return particle->charge();
    }

    std::string_view name() const {
        return particle->name();
    }
};

#endif
