def add_reward_points(current_points, points_earned):
    total_points = current_points + points_earned
    return total_points

total_points = 100
total_points = add_reward_points(total_points, 50)

print("Đã cộng thêm 50 điểm.")
print("Tổng điểm hiện tại của khách hàng:", total_points)