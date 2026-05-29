### **Implementation Report:**



#### **1. Algorithm Descriptions \& Operational Logic**



##### **Minimax Search Algorithm**



The Minimax algorithm is a decision-making framework designed for zero-sum, two-player games. It builds a complete, depth-first Directed      Acyclic Graph (DAG) representation of all possible game states.

\~The Maximizer (AI, "O") tries to pick the move that yields the highest numeric score.

\~The Minimizer (Player, "X") tries to choose moves that yield the lowest numeric score.

\~The game tree is evaluated from the leaf terminal states back up to the current root state.







#### **Alpha-Beta Pruning Search**



Alpha-Beta Pruning is an optimization technique used with the Minimax algorithm in game-playing AI. While Minimax evaluates every possible move and outcome, Alpha-Beta Pruning improves efficiency by eliminating branches of the game tree that cannot influence the final decision.



The algorithm maintains two values during the search:



\~Alpha (α): The best score that the maximizing player can guarantee so far.

\~Beta (β): The best score that the minimizing player can guarantee so far.



As the search progresses, if the algorithm finds that the current branch cannot produce a better result than the already explored branches, that branch is ignored. This condition occurs when β becomes less than or equal to α. Since neither player would choose that path under optimal play, exploring it further would be unnecessary.



By pruning such branches, Alpha-Beta Pruning significantly reduces the number of states that need to be evaluated while still producing the same optimal move as the standard Minimax algorithm. As a result, it allows game-playing agents to make decisions faster and search deeper within the same amount of time.







##### **Heuristic Alpha-Beta Search**



Heuristic Alpha-Beta Search is an extension of the Alpha-Beta Pruning algorithm that is used when the search space becomes too large to explore completely. In many real-world problems and complex games, searching all possible future states until the end of the game is computationally expensive and often impractical.



To overcome this limitation, a depth limit is introduced. Once the search reaches the specified depth, the algorithm stops expanding further nodes and uses a heuristic evaluation function to estimate the quality of the current state instead of waiting for an actual win, loss, or draw.



In this implementation, the evaluation function examines the current Tic-Tac-Toe board and assigns a score based on potential winning opportunities. If the AI has two matching symbols in a row with one empty position remaining, positive points are added because it is close to winning. Similarly, if the human player has a potential winning move, points are subtracted to indicate a threat that should be blocked.



By combining Alpha-Beta Pruning with heuristic evaluation, the algorithm can make intelligent decisions without exploring the entire game tree. This significantly reduces computation time while still producing strong moves, making it suitable for games and applications with large state spaces.



##### **Monte Carlo Tree Search (MCTS)**



Monte Carlo Tree Search (MCTS) is a decision-making algorithm commonly used in games and artificial intelligence. Unlike Minimax and Alpha-Beta Pruning, MCTS does not attempt to explore every possible game state or depend on predefined evaluation functions. Instead, it estimates the best move by performing a large number of random simulations and learning from their outcomes.



The algorithm works through four main phases:



\->selection:

The search begins at the root node and repeatedly selects the most promising child nodes until a node suitable for expansion is reached. This selection is guided by the Upper Confidence Bound for Trees (UCT) formula, which balances exploration of new moves with exploitation of moves that have performed well in previous simulations.



\->Expansion:

If the selected node is not a terminal state and contains unexplored legal moves, a new child node representing one of those moves is added to the search tree.



\->Simulation (Rollout):

Starting from the newly created node, the algorithm plays the remainder of the game using random moves for both players until a win, loss, or draw is reached. The result of this simulation provides an estimate of how good the selected move may be.



\->Backpropagation:

Once the simulation ends, the outcome is propagated back through all nodes involved in the current path. Each node updates its visit count and win statistics based on the result of the simulation.



By repeatedly performing these four steps, MCTS gradually builds a more accurate understanding of the game tree. Moves that consistently lead to successful outcomes receive higher visit counts and win rates, making them more likely to be selected. This approach allows MCTS to handle large and complex search spaces efficiently, which is why it is widely used in modern game-playing systems and strategic decision-making applications.



##### **Verification Test Cases and Correctness Analysis**



To verify the correctness of the implemented search algorithms, several Tic-Tac-Toe board configurations were tested. The objective was to ensure that Minimax, Alpha-Beta Pruning, Heuristic Alpha-Beta Search, and Monte Carlo Tree Search (MCTS) consistently selected the most appropriate move according to the current game state.



**Test Case 1: Immediate Winning Opportunity**



**Initial Board**





O | O |

\---------

X | X |

\---------

 |   |





Board Representation:



\['O', 'O', ' ', 'X', 'X', ' ', ' ', ' ', ' ']





**Expected Result:**

The AI should select index 2.



**Explanation:**

Placing an "O" at index 2 completes the first row and results in an immediate win. Since this move guarantees victory, all four algorithms should identify it as the best possible action. Minimax and Alpha-Beta recognize it as a terminal winning state, while Heuristic Alpha-Beta assigns it the highest evaluation score. In MCTS, repeated simulations from this move lead to a very high success rate, making it the preferred choice.



**Test Case 2: Blocking an Opponent's Winning Move**



Initial Board



X |   | O

\---------

X |   |

\---------

 |   |





Board Representation:



\['X', ' ', 'O', 'X', ' ', ' ', ' ', ' ', ' ']



Expected Result:

The AI should select index 6.



**Explanation:**

The opponent already has two "X" symbols in the first column. If the AI does not place an "O" at index 6, the opponent can win on the next turn. Therefore, the optimal strategy is to block the threat immediately. All four algorithms should recognize this defensive move as the best option to avoid a guaranteed loss.



**Test Case 3: Empty Board Initialization**



Initial Board



 |   |

\---------

  |   |

\---------

  |   |





**Expected Result:**



\* Minimax and Alpha-Beta Pruning choose one of the optimal opening moves.

\* Heuristic Alpha-Beta generally prefers the center position (index 4).

\* MCTS often focuses on the center because simulations from that position tend to produce better long-term outcomes.



**Explanation:**

An empty board represents the starting state of the game. Since many opening moves have similar strategic value, different algorithms may choose different positions. However, the center square is often considered the strongest opening move because it participates in the greatest number of possible winning combinations. As a result, heuristic-based methods and MCTS frequently favor the center position.



**Conclusion**



The results obtained from the above test cases confirm that all four search algorithms behave correctly under both offensive and defensive scenarios. The algorithms successfully identify immediate winning opportunities, prevent opponent victories, and make reasonable opening decisions from an empty board. While Minimax guarantees optimal play through exhaustive search, Alpha-Beta Pruning achieves the same result with improved efficiency. Heuristic Alpha-Beta further reduces computation by evaluating intermediate states, and Monte Carlo Tree Search uses simulation-based decision making to handle larger search spaces effectively.



#### **Question 2: AI-Based Travel Planner (Japan Domain)**



System Overview



The developed system is an AI-based Travel Planner designed for tourists who want to visit different cities in Japan. The system uses a predefined knowledge base containing information about tourist attractions, food items, hotels, and estimated costs. Based on the user's preferences such as destination, budget, and trip duration, the planner generates a personalized travel itinerary.



Unlike traditional search-based approaches, this system makes decisions using information stored in its knowledge base. This allows the planner to recommend suitable places, food options, and accommodations while considering the user's budget constraints.



System Components



1\. Knowledge Base:



The knowledge base acts as the central repository of information used by the travel planner. It stores details related to different Japanese cities, including:



\* Tourist attractions

\* Popular local foods

\* Hotel categories

\* Estimated travel expenses



This information helps the system generate recommendations that are relevant to the selected destination.



2\. Budget Evaluation Module:



The planner analyzes the budget provided by the user and determines the most suitable hotel category and travel options. Based on the available budget, the system can recommend budget, standard, or luxury accommodations.



If the estimated trip cost exceeds the specified budget, the system informs the user and suggests adjusting the travel plan accordingly.



3\. Itinerary Generation Module:



After collecting user preferences, the system automatically creates a day-wise travel plan. For each day, the planner selects tourist attractions and recommends local food items associated with the chosen city. To mprove the quality of recommendations, the system avoids repeatedly selecting the same attraction during consecutive days whenever possible.



4\. Recommendation Engine:



The recommendation engine combines information from different parts of the knowledge base to generate a complete travel experience. Along with tourist places, the system also suggests popular local dishes and cultural specialties, making the itinerary more informative and personalized.



Working Procedure:



1\. The user enters the destination city.

2\. The user specifies the number of travel days.

3\. The user provides the available budget.

4\. The system retrieves relevant information from the knowledge base.

5\. Suitable hotels, attractions, and food recommendations are selected.

6\. A day-wise travel itinerary is generated.

7\. The total estimated cost is calculated and displayed.



Advantages:



\* Generates personalized travel plans.

\* Provides budget-aware recommendations.

\* Reduces manual effort in trip planning.

\* Combines tourism and food recommendations.

\* Produces a structured itinerary automatically.



#### **Question 3: Knowledge Graph Architecture and Tools**



A Knowledge Graph is a way of representing information by connecting entities and their relationships. Unlike traditional databases, it stores data as interconnected nodes and links, making relationships easier to understand and query.



**Components:**



Nodes: Represent entities such as Tokyo, Kyoto, Sushi, and Tokyo Skytree.



Relationships (Edges): Represent connections between entities, such as:



\* has\_attraction

\* offers\_food

\* has\_cost\_category



**Knowledge Triples:**



Knowledge is represented in the form:



Subject → Predicate → Object



**Examples:**



Tokyo → has\_cost\_category → High

Tokyo → offers\_food → Sushi

Kyoto → has\_attraction → Fushimi Inari Shrine



**Tools Used:**



Protégé: Used for creating ontologies and defining relationships.

Neo4j: A graph database used to store and query connected data.

RDFLib: A Python library for creating and managing RDF triples.



**Conclusion:**



The Knowledge Graph helps organize tourism-related information by connecting cities, attractions, and food recommendations through meaningful relationships, making information retrieval more efficient and structured.





#### **Question 4: Probabilistic Modeling with Bayesian Networks**



A Bayesian Network is a probabilistic graphical model that represents variables and their dependencies using a Directed Acyclic Graph (DAG). It is commonly used for prediction, decision-making, and reasoning under uncertainty.



**Student Performance Prediction:**



In this project, a Bayesian Network is used to predict a student's exam performance based on four factors:



\* Attendance

\* Gym Hours

\* Study Hours

\* Play Time



These factors act as parent nodes, while ExamResult is the child node whose outcome depends on the combination of all parent variables.



**Conditional Probability Distribution (CPD):**



Each parent variable has two possible states: High (1) or Low (0). Since there are four parent variables, the network considers 16 possible combinations and assigns probabilities for passing or failing in each case using a CPD table.



**Inference:**



The system uses the \*\*Variable Elimination\*\* algorithm to calculate probabilities. When evidence is provided, such as high attendance and study hours, the network computes the probability of a good exam result based on the learned relationships.



**Conclusion:**



Bayesian Networks provide an effective way to model uncertainty and analyze how different factors influence outcomes. In this project, they help predict student performance using probabilistic reasoning.







