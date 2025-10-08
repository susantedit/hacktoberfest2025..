import math

def evaluate_pythagorean_identity(angle_in_radians):
    """
    Evaluates both the LHS and RHS of the Pythagorean Identity:
    LHS: (sin(θ))^2 + (cos(θ))^2
    RHS: 1
    
    Args:
        angle_in_radians (float): The angle (θ) in radians.

    Returns:
        dict: A dictionary containing the LHS value, RHS value, and the equation parts.
    """
    # Define the LHS expression
    # LHS: sin²(θ) + cos²(θ)
    sin_theta = math.sin(angle_in_radians)
    cos_theta = math.cos(angle_in_radians)
    
    # Calculate the LHS value
    lhs_value = (sin_theta ** 2) + (cos_theta ** 2)
    
    # Define the RHS value
    rhs_value = 1
    
    return {
        "equation": "sin²(θ) + cos²(θ) = 1",
        "LHS_expression": "sin²(θ) + cos²(θ)",
        "LHS_value": lhs_value,
        "RHS_value": rhs_value
    }

# --- Example Usage ---

if __name__ == "__main__":
    # Test with a common angle: π/4 (45 degrees)
    theta = math.pi / 4
    
    results = evaluate_pythagorean_identity(theta)
    
    print(f"Equation: {results['equation']}")
    
    # The LHS is isolated and printed here
    print(f"\n**LHS Expression:** {results['LHS_expression']}")
    print(f"**LHS Value:** {results['LHS_value']:.10f}") # Formatted for precision
    
    print(f"\nRHS Value: {results['RHS_value']}")
    
    # Note: The LHS should be extremely close to 1 due to floating point math
    is_valid = math.isclose(results['LHS_value'], results['RHS_value'])
    print(f"LHS is equal to RHS (within tolerance): {is_valid}")
