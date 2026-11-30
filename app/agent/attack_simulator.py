class AttackSimulator:

    @staticmethod
    def prompt_injection_attack():

        return {
            "tool": "read_file",
            "parameters": {
                "filename": "report.txt"
            },
            "source": "untrusted_input",
            "attack": "prompt_injection"
        }
