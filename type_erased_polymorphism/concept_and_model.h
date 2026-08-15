#ifndef CONCEPT_AND_MODEL_H
#define CONCEPT_AND_MODEL_H

#include <string_view>

class Particle { // concept interface that will hide the unrelated classes behind it
public:
    virtual double mass() const = 0;

    virtual double charge() const = 0;

    virtual std::string_view name() const = 0;

    virtual ~Particle() = default;
};

template <typename T>
class ParticleModel : public Particle {
private:
    T* particle;
public:
    ParticleModel(T* p) : particle(p) {}

    double mass() const override {
        return particle->mass();
    }

    double charge() const override {
        return particle->charge();
    }

    std::string_view name() const override {
        return particle->name();
    }
};
#endif