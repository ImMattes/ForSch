# 🌍 Ecosystem Simulation

## 🌱 About the Project

Ecosystem Simulation is a Python project that demonstrates how different weather conditions affect animal populations and vegetation.

The simulation runs for **6 seasons**. Each season, the user chooses the weather and observes how the ecosystem changes.

## 🐾 Starting Ecosystem

The simulation starts with three animal species:

| Animal | Population |
|---|---:|
| Rabbits 🐰 | 30 |
| Foxes 🦊 | 8 |
| Deer 🦌 | 15 |

**Starting vegetation:** 50 / 100

## ☀️ Weather Conditions

The user can choose between three weather conditions:

**Good Weather**
- Vegetation increases by 10.
- Rabbits increase by 4.
- Foxes increase by 1.
- Deer increase by 3.

**Drought**
- Vegetation decreases by 15.
- Rabbits decrease by 5.
- Foxes decrease by 2.
- Deer decrease by 4.

**Cold Winter**
- Vegetation decreases by 5.
- Rabbits decrease by 3.
- Foxes decrease by 2.
- Deer decrease by 2.

## ⚙️ Main Functions

**`apply_weather()`**
- Asks the user to choose the weather.
- Updates the season.
- Changes vegetation and animal populations.
- Applies additional population changes.

**`calculate_population()`**
- Calculates the total population of all animal species.

**`show_ecosystem()`**
- Displays the current season and weather.
- Shows animal populations and vegetation.
- Displays the total population and largest species.
- Shows the final report after six seasons.

**`find_largest_species()`**
- Finds the animal species with the highest population.

**`update_ecosystem()`**
- Keeps vegetation between 0 and 100.
- Prevents animal populations from becoming negative.
- Ends the simulation if a species becomes extinct.

**`final_report()`**
- Evaluates the ecosystem after six seasons.

## 📊 Ecosystem Status

The simulation can end with three possible results:

- 🟢 **Healthy Ecosystem** – Vegetation is at least 50 and animal population is at least 50.
- 🟡 **Unstable Ecosystem** – Animal population is at least 25.
- 🔴 **Critical Ecosystem** – Animal population is below 25.

## 🎮 How to Play

1. Run the Python program.
2. Choose one of the three weather conditions.
3. Observe the changes in the ecosystem.
4. Repeat for six seasons.
5. Check the final ecosystem status.

**Note:** The simulation ends immediately if any animal species reaches zero.

## 🎯 Project Goal

The goal of this project is to demonstrate how weather, vegetation and animal populations influence each other.

It shows how changes in one part of an ecosystem can affect the entire environment.