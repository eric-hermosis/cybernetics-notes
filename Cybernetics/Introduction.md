# Introduction

In recent years, neural networks have developed the ability to emulate certain cognitive processes with an unprecedented level of performance. A prominent example of these architectures is sequence to sequence transformer models, known as transformers ([Vaswani et al., 2017](References.md#vaswani2017attention)), which have become the current paradigm for information processing in language tasks, speech recognition, and computer vision, demonstrating outstanding performance in each of these domains.

Despite their success, many of the mechanisms underlying their operation are introduced heuristically, without a theoretical framework explaining their internal dynamics. This raises the need for a conceptual approach that connects the behavior of these networks with fundamental principles of physics, allowing the interaction of their units to be interpreted as processes governed by thermodynamic and statistical laws.

In this book, we show that it is possible to develop a thermodynamic model that systematically derives the activation functions used in current architectures. This model not only explains the functioning of these mechanisms but also opens the possibility of developing new architectures and functional extensions based on physical and biological principles.

To develop this model, an artificial neuron is described as a thermodynamic system with internal energy in equilibrium with a thermal bath. Using the concept of equilibrium, the integration of signals in biological neurons ([Dayan & Abbott, 2001](References.md#dayan2001theoretical))  is modeled as a reversible process, while activation is represented as an irreversible  process with entropy production. This framework allows for the systematic derivation of a family of widely used activation functions.
 
The same model is then used to introduce an excitation–inhibition mechanism inspired by biological neurons. Then, the attention mechanism emerges as a generalization for a model with an arbitrary number of possible responses.

To address the limitations of a single-neuron model, the concept of ensembles of models and coordinated responses is introduced, explaining within this framework the operation of classifier models and sequence transformers.

Finally, a generalization of ensembles is introduced based on the grand canonical formalism of thermodynamics. As a proof of concept, a mechanism for synaptic suppression and selective activation inspired by biological neurons is proposed.

We refer to any unit or ensemble of units whose activity follows the statistical rules of the canonical ensemble as a hermotic canonical machine. 

Later, this work presents a fundamental theory of artificial learning that aims to explain existing optimization algorithms used to train artificial intelligence models and to support the development of new ones. Employing geometric and Hamiltonian formalisms to derive the equations governing learning dynamics we provide a physical grounding for the learning process and show that learning can be understood as a thermodynamic process in which models evolve through a succession of equilibrium states.