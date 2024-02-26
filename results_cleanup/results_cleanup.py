def main():

    # replace
    with open("../LearnedModel.dot", "rt") as file:
        with open("LearnedModel_clean.dot", "x") as clean:
            for line in file:
                new_line = line
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/index.html;BUTTON;0;Open front right door",
                                        "front_right_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/index.html;BUTTON;1;Open front left door",
                                        "front_left_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/index.html;BUTTON;2;Open back right door",
                                        "back_right_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/index.html;BUTTON;3;Open back left door",
                                        "back_left_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/index.html;BUTTON;4;Lock car",
                                        "lock_unlock")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/index.html;BUTTON;5;Tick 10",
                                        "tick_10")

                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/armed.html;BUTTON;0;Open front right door",
                                        "front_right_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/armed.html;BUTTON;1;Open front left door",
                                        "front_left_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/armed.html;BUTTON;2;Open back right door",
                                        "back_right_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/armed.html;BUTTON;3;Open back left door",
                                        "back_left_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/armed.html;BUTTON;4;Lock car",
                                        "lock_unlock")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/armed.html;BUTTON;5;Tick 10",
                                        "tick_10")

                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/alarm.html;BUTTON;0;Open front right door",
                                        "front_right_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/alarm.html;BUTTON;1;Open front left door",
                                        "front_left_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/alarm.html;BUTTON;2;Open back right door",
                                        "back_right_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/alarm.html;BUTTON;3;Open back left door",
                                        "back_left_door")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/alarm.html;BUTTON;4;Lock car",
                                        "lock_unlock")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/alarm.html;BUTTON;5;Tick 10",
                                        "tick_10")

                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/index.html", "NORMAL")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/armed.html", "ARMED")
                new_line = new_line.replace("https://ki-re-ru.github.io/CarAlarmSystem_Demo/alarm.html", "ALARM")

                clean.write(new_line)


    # remove self loops
    with open("LearnedModel_clean.dot", "rt") as file:
        with open("LearnedModel_clean_no-selfloops.dot", "x") as clean_no_selfloops:
            for line in file:
                tokens = line.split(" ")
                if len(tokens) > 3:
                    if tokens[0] == tokens[2]:
                        continue
                    else:
                        clean_no_selfloops.write(line)
                else:
                    clean_no_selfloops.write(line)


if __name__ == "__main__":
    main()