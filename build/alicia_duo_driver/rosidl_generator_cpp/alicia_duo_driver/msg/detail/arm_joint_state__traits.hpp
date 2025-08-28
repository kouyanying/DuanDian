// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from alicia_duo_driver:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__TRAITS_HPP_
#define ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "alicia_duo_driver/msg/detail/arm_joint_state__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__traits.hpp"

namespace alicia_duo_driver
{

namespace msg
{

inline void to_flow_style_yaml(
  const ArmJointState & msg,
  std::ostream & out)
{
  out << "{";
  // member: header
  {
    out << "header: ";
    to_flow_style_yaml(msg.header, out);
    out << ", ";
  }

  // member: joint1
  {
    out << "joint1: ";
    rosidl_generator_traits::value_to_yaml(msg.joint1, out);
    out << ", ";
  }

  // member: joint2
  {
    out << "joint2: ";
    rosidl_generator_traits::value_to_yaml(msg.joint2, out);
    out << ", ";
  }

  // member: joint3
  {
    out << "joint3: ";
    rosidl_generator_traits::value_to_yaml(msg.joint3, out);
    out << ", ";
  }

  // member: joint4
  {
    out << "joint4: ";
    rosidl_generator_traits::value_to_yaml(msg.joint4, out);
    out << ", ";
  }

  // member: joint5
  {
    out << "joint5: ";
    rosidl_generator_traits::value_to_yaml(msg.joint5, out);
    out << ", ";
  }

  // member: joint6
  {
    out << "joint6: ";
    rosidl_generator_traits::value_to_yaml(msg.joint6, out);
    out << ", ";
  }

  // member: but1
  {
    out << "but1: ";
    rosidl_generator_traits::value_to_yaml(msg.but1, out);
    out << ", ";
  }

  // member: but2
  {
    out << "but2: ";
    rosidl_generator_traits::value_to_yaml(msg.but2, out);
    out << ", ";
  }

  // member: gripper
  {
    out << "gripper: ";
    rosidl_generator_traits::value_to_yaml(msg.gripper, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ArmJointState & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: header
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "header:\n";
    to_block_style_yaml(msg.header, out, indentation + 2);
  }

  // member: joint1
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "joint1: ";
    rosidl_generator_traits::value_to_yaml(msg.joint1, out);
    out << "\n";
  }

  // member: joint2
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "joint2: ";
    rosidl_generator_traits::value_to_yaml(msg.joint2, out);
    out << "\n";
  }

  // member: joint3
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "joint3: ";
    rosidl_generator_traits::value_to_yaml(msg.joint3, out);
    out << "\n";
  }

  // member: joint4
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "joint4: ";
    rosidl_generator_traits::value_to_yaml(msg.joint4, out);
    out << "\n";
  }

  // member: joint5
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "joint5: ";
    rosidl_generator_traits::value_to_yaml(msg.joint5, out);
    out << "\n";
  }

  // member: joint6
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "joint6: ";
    rosidl_generator_traits::value_to_yaml(msg.joint6, out);
    out << "\n";
  }

  // member: but1
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "but1: ";
    rosidl_generator_traits::value_to_yaml(msg.but1, out);
    out << "\n";
  }

  // member: but2
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "but2: ";
    rosidl_generator_traits::value_to_yaml(msg.but2, out);
    out << "\n";
  }

  // member: gripper
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "gripper: ";
    rosidl_generator_traits::value_to_yaml(msg.gripper, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ArmJointState & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace alicia_duo_driver

namespace rosidl_generator_traits
{

[[deprecated("use alicia_duo_driver::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const alicia_duo_driver::msg::ArmJointState & msg,
  std::ostream & out, size_t indentation = 0)
{
  alicia_duo_driver::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use alicia_duo_driver::msg::to_yaml() instead")]]
inline std::string to_yaml(const alicia_duo_driver::msg::ArmJointState & msg)
{
  return alicia_duo_driver::msg::to_yaml(msg);
}

template<>
inline const char * data_type<alicia_duo_driver::msg::ArmJointState>()
{
  return "alicia_duo_driver::msg::ArmJointState";
}

template<>
inline const char * name<alicia_duo_driver::msg::ArmJointState>()
{
  return "alicia_duo_driver/msg/ArmJointState";
}

template<>
struct has_fixed_size<alicia_duo_driver::msg::ArmJointState>
  : std::integral_constant<bool, has_fixed_size<std_msgs::msg::Header>::value> {};

template<>
struct has_bounded_size<alicia_duo_driver::msg::ArmJointState>
  : std::integral_constant<bool, has_bounded_size<std_msgs::msg::Header>::value> {};

template<>
struct is_message<alicia_duo_driver::msg::ArmJointState>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__TRAITS_HPP_
