# ==========================
# Question 2: Strategic Tile Shatter
# Dynamic Programming (Interval DP) solution
# This program computes the maximum points achievable
# by shattering tiles in an optimal order.
# ==========================

def max_points(tile_multipliers):
    """
    Compute the maximum total points obtainable by optimally
    shattering all tiles using Dynamic Programming.

    The strategy is based on choosing which tile is shattered LAST
    in each subarray.
    """
    
    # Pad the tile list with 1 on both ends.
    # These represent the virtual tiles for out-of-bounds cases.
    tiles = [1] + tile_multipliers + [1]
    
    n = len(tile_multipliers)
    
    # dp[left][right] represents the maximum points obtainable
    # by shattering all tiles between indices left and right (inclusive).
    # Indices are 1-based due to padding.
    dp = [[0] * (n + 2) for _ in range(n + 2)]
    
    # Iterate over subarray lengths from 1 to n
    for length in range(1, n + 1):
        
        # Determine the left boundary of the subarray
        for left in range(1, n - length + 2):
            right = left + length - 1
            
            # Try each tile k as the LAST tile to shatter
            for k in range(left, right + 1):
                
                # Points gained by shattering tile k last:
                # - dp[left][k-1]: points from left subproblem
                # - tiles[left-1] * tiles[k] * tiles[right+1]: points from bursting k
                # - dp[k+1][right]: points from right subproblem
                dp[left][right] = max(
                    dp[left][right],
                    dp[left][k - 1]
                    + tiles[left - 1] * tiles[k] * tiles[right + 1]
                    + dp[k + 1][right]
                )
    
    # Final answer: maximum points for shattering all tiles
    return dp[1][n]

# =======================
# Main Program
# =======================
def main():
    print("Strategic Tile Shatter - Maximum Points Calculator")
    
    try:
        # Read number of tiles from user
        n = int(input("Enter the number of tiles: "))
        if n <= 0:
            print("Number of tiles must be positive.")
            return
        
        tiles = []
        
        # Read multiplier for each tile
        for i in range(n):
            while True:
                val = input(f"Enter multiplier for tile {i+1}: ").strip()
                try:
                    multiplier = int(val)
                    tiles.append(multiplier)
                    break
                except ValueError:
                    print("Please enter a valid integer.")
        
        # Compute maximum achievable points
        max_total = max_points(tiles)
        
        # Display the result
        print(f"\nMaximum total points achievable (optimal order): {max_total}")
    
    except ValueError:
        print("Invalid input. Please enter numeric values.")

# Program entry point
if __name__ == "__main__":
    main()
