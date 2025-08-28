// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from alicia_duo_driver:msg/ArmJointState.idl
// generated code does not contain a copyright notice

#ifndef ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_H_
#define ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'header'
#include "std_msgs/msg/detail/header__struct.h"

/// Struct defined in msg/ArmJointState in the package alicia_duo_driver.
/**
  * Standard Header
 */
typedef struct alicia_duo_driver__msg__ArmJointState
{
  std_msgs__msg__Header header;
  /// Main six joint angles (radians)
  float joint1;
  float joint2;
  float joint3;
  float joint4;
  float joint5;
  float joint6;
  /// Button states (assuming these are simple integers)
  int32_t but1;
  int32_t but2;
  /// Gripper angle (radians)
  float gripper;
} alicia_duo_driver__msg__ArmJointState;

// Struct for a sequence of alicia_duo_driver__msg__ArmJointState.
typedef struct alicia_duo_driver__msg__ArmJointState__Sequence
{
  alicia_duo_driver__msg__ArmJointState * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} alicia_duo_driver__msg__ArmJointState__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // ALICIA_DUO_DRIVER__MSG__DETAIL__ARM_JOINT_STATE__STRUCT_H_
