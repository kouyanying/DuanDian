// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from alicia_duo_driver:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__BUILDER_HPP_
#define ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "alicia_duo_driver/msg/detail/arm_joint_state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace alicia_duo_driver
{

namespace msg
{

namespace builder
{

class Init_ArmJointState_gripper
{
public:
  explicit Init_ArmJointState_gripper(::alicia_duo_driver::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  ::alicia_duo_driver::msg::ArmJointState gripper(::alicia_duo_driver::msg::ArmJointState::_gripper_type arg)
  {
    msg_.gripper = std::move(arg);
    return std::move(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

class Init_ArmJointState_but2
{
public:
  explicit Init_ArmJointState_but2(::alicia_duo_driver::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_gripper but2(::alicia_duo_driver::msg::ArmJointState::_but2_type arg)
  {
    msg_.but2 = std::move(arg);
    return Init_ArmJointState_gripper(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

class Init_ArmJointState_but1
{
public:
  explicit Init_ArmJointState_but1(::alicia_duo_driver::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_but2 but1(::alicia_duo_driver::msg::ArmJointState::_but1_type arg)
  {
    msg_.but1 = std::move(arg);
    return Init_ArmJointState_but2(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

class Init_ArmJointState_joint6
{
public:
  explicit Init_ArmJointState_joint6(::alicia_duo_driver::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_but1 joint6(::alicia_duo_driver::msg::ArmJointState::_joint6_type arg)
  {
    msg_.joint6 = std::move(arg);
    return Init_ArmJointState_but1(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

class Init_ArmJointState_joint5
{
public:
  explicit Init_ArmJointState_joint5(::alicia_duo_driver::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_joint6 joint5(::alicia_duo_driver::msg::ArmJointState::_joint5_type arg)
  {
    msg_.joint5 = std::move(arg);
    return Init_ArmJointState_joint6(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

class Init_ArmJointState_joint4
{
public:
  explicit Init_ArmJointState_joint4(::alicia_duo_driver::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_joint5 joint4(::alicia_duo_driver::msg::ArmJointState::_joint4_type arg)
  {
    msg_.joint4 = std::move(arg);
    return Init_ArmJointState_joint5(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

class Init_ArmJointState_joint3
{
public:
  explicit Init_ArmJointState_joint3(::alicia_duo_driver::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_joint4 joint3(::alicia_duo_driver::msg::ArmJointState::_joint3_type arg)
  {
    msg_.joint3 = std::move(arg);
    return Init_ArmJointState_joint4(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

class Init_ArmJointState_joint2
{
public:
  explicit Init_ArmJointState_joint2(::alicia_duo_driver::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_joint3 joint2(::alicia_duo_driver::msg::ArmJointState::_joint2_type arg)
  {
    msg_.joint2 = std::move(arg);
    return Init_ArmJointState_joint3(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

class Init_ArmJointState_joint1
{
public:
  explicit Init_ArmJointState_joint1(::alicia_duo_driver::msg::ArmJointState & msg)
  : msg_(msg)
  {}
  Init_ArmJointState_joint2 joint1(::alicia_duo_driver::msg::ArmJointState::_joint1_type arg)
  {
    msg_.joint1 = std::move(arg);
    return Init_ArmJointState_joint2(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

class Init_ArmJointState_header
{
public:
  Init_ArmJointState_header()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_ArmJointState_joint1 header(::alicia_duo_driver::msg::ArmJointState::_header_type arg)
  {
    msg_.header = std::move(arg);
    return Init_ArmJointState_joint1(msg_);
  }

private:
  ::alicia_duo_driver::msg::ArmJointState msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::alicia_duo_driver::msg::ArmJointState>()
{
  return alicia_duo_driver::msg::builder::Init_ArmJointState_header();
}

}  // namespace alicia_duo_driver

#endif  // ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__BUILDER_HPP_
