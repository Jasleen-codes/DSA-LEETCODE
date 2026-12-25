
class Solution:
    def flipLights(self, n: int, presses: int) -> int:

        states = [[1] * n]

        for _ in range(presses):
            next_states = []

            for state in states:
                for button in range(4):
                    new_state = state.copy()

                    if button == 0:
                        for i in range(n):
                            new_state[i] = 1 - new_state[i]

                    elif button == 1:
                        for i in range(n):
                            if i % 2 == 1:
                                new_state[i] = 1 - new_state[i]

                    elif button == 2:
                        for i in range(n):
                            if i % 2 == 0:
                                new_state[i] = 1 - new_state[i]

                    elif button == 3:
                        for i in range(n):
                            if i % 3 == 0:
                                new_state[i] = 1 - new_state[i]

                    if new_state not in next_states:
                        next_states.append(new_state)

            states = next_states

        return len(states)
