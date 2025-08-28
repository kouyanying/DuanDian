// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from alicia_duo_driver:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_HPP_
#define ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__alicia_duo_driver__msg__ArmJointState __attribute__((deprecated))
#else
# define DEPRECATED__alicia_duo_driver__msg__ArmJointState __declspec(deprecated)
#endif

namespace alicia_duo_driver
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct ArmJointState_
{
  using Type = ArmJointState_<ContainerAllocator>;

  explicit ArmJointState_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->joint1 = 0.0f;
      this->joint2 = 0.0f;
      this->joint3 = 0.0f;
      this->joint4 = 0.0f;
      this->joint5 = 0.0f;
      this->joint6 = 0.0f;
      this->but1 = 0l;
      this->but2 = 0l;
      this->gripper = 0.0f;
    }
  }

  explicit ArmJointState_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : header(_alloc, _init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->joint1 = 0.0f;
      this->joint2 = 0.0f;
      this->joint3 = 0.0f;
      this->joint4 = 0.0f;
      this->joint5 = 0.0f;
      this->joint6 = 0.0f;
      this->but1 = 0l;
      this->but2 = 0l;
      this->gripper = 0.0f;
    }
  }

  // field types and members
  using _header_type =
    std_msgs::msg::Header_<ContainerAllocator>;
  _header_type header;
  using _joint1_type =
    float;
  _joint1_type joint1;
  using _joint2_type =
    float;
  _joint2_type joint2;
  using _joint3_type =
    float;
  _joint3_type joint3;
  using _joint4_type =
    float;
  _joint4_type joint4;
  using _joint5_type =
    float;
  _joint5_type joint5;
  using _joint6_type =
    float;
  _joint6_type joint6;
  using _but1_type =
    int32_t;
  _but1_type but1;
  using _but2_type =
    int32_t;
  _but2_type but2;
  using _gripper_type =
    float;
  _gripper_type gripper;

  // setters for named parameter idiom
  Type & set__header(
    const std_msgs::msg::Header_<ContainerAllocator> & _arg)
  {
    this->header = _arg;
    return *this;
  }
  Type & set__joint1(
    const float & _arg)
  {
    this->joint1 = _arg;
    return *this;
  }
  Type & set__joint2(
    const float & _arg)
  {
    this->joint2 = _arg;
    return *this;
  }
  Type & set__joint3(
    const float & _arg)
  {
    this->joint3 = _arg;
    return *this;
  }
  Type & set__joint4(
    const float & _arg)
  {
    this->joint4 = _arg;
    return *this;
  }
  Type & set__joint5(
    const float & _arg)
  {
    this->joint5 = _arg;
    return *this;
  }
  Type & set__joint6(
    const float & _arg)
  {
    this->joint6 = _arg;
    return *this;
  }
  Type & set__but1(
    const int32_t & _arg)
  {
    this->but1 = _arg;
    return *this;
  }
  Type & set__but2(
    const int32_t & _arg)
  {
    this->but2 = _arg;
    return *this;
  }
  Type & set__gripper(
    const float & _arg)
  {
    this->gripper = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    alicia_duo_driver::msg::ArmJointState_<ContainerAllocator> *;
  using ConstRawPtr =
    const alicia_duo_driver::msg::ArmJointState_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<alicia_duo_driver::msg::ArmJointState_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<alicia_duo_driver::msg::ArmJointState_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      alicia_duo_driver::msg::ArmJointState_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<alicia_duo_driver::msg::ArmJointState_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      alicia_duo_driver::msg::ArmJointState_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<alicia_duo_driver::msg::ArmJointState_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<alicia_duo_driver::msg::ArmJointState_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<alicia_duo_driver::msg::ArmJointState_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__alicia_duo_driver__msg__ArmJointState
    std::shared_ptr<alicia_duo_driver::msg::ArmJointState_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__alicia_duo_driver__msg__ArmJointState
    std::shared_ptr<alicia_duo_driver::msg::ArmJointState_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ArmJointState_ & other) const
  {
    if (this->header != other.header) {
      return false;
    }
    if (this->joint1 != other.joint1) {
      return false;
    }
    if (this->joint2 != other.joint2) {
      return false;
    }
    if (this->joint3 != other.joint3) {
      return false;
    }
    if (this->joint4 != other.joint4) {
      return false;
    }
    if (this->joint5 != other.joint5) {
      return false;
    }
    if (this->joint6 != other.joint6) {
      return false;
    }
    if (this->but1 != other.but1) {
      return false;
    }
    if (this->but2 != other.but2) {
      return false;
    }
    if (this->gripper != other.gripper) {
      return false;
    }
    return true;
  }
  bool operator!=(const ArmJointState_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ArmJointState_

// alias to use template instance with default allocator
using ArmJointState =
  alicia_duo_driver::msg::ArmJointState_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace alicia_duo_driver

#endif  // ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_HPP_
