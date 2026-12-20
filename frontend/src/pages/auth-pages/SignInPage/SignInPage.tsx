import React, { useState } from "react";
import { Link } from "react-router-dom";
import {
    HiOutlineUser,
    HiOutlineLockClosed,
    HiOutlineEye,
    HiOutlineEyeSlash,
} from "react-icons/hi2";

function SignInPage() {
    // Form input state
    const [formData, setFormData] = useState({
        identifier: "",
        password: "",
        rememberMe: false,
    });

    // Toggle password visibility
    const [showPassword, setShowPassword] = useState(false);

    // Handle standard input changes
    const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        const { name, value, type, checked } = e.target;
        setFormData((prev) => ({
            ...prev,
            [name]: type === "checkbox" ? checked : value,
        }));
    };

    // Toggle password eye icon
    const handleTogglePassword = () => {
        setShowPassword((prev) => !prev);
    };

    // Handle form submission
    const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        // Submission logic placeholder
        console.log("Sign in credentials submitted:", formData);
    };

    return (
        <div className="font-DanaRegular flex min-h-screen w-full items-center justify-center bg-slate-50 p-4 text-slate-800 selection:bg-amber-500/20 selection:text-amber-700 sm:p-6">
            {/* ------------------------------------------------------------------ */}
            {/* Background Soft Glow Blobs (Static, Consistent with Auth layout)  */}
            {/* ------------------------------------------------------------------ */}
            <div className="pointer-events-none absolute top-0 right-1/4 h-95 w-95 rounded-full bg-amber-400/15 blur-[120px]" />
            <div className="pointer-events-none absolute bottom-0 left-1/4 h-95 w-95 rounded-full bg-orange-500/10 blur-[120px]" />

            {/* ------------------------------------------------------------------ */}
            {/* Central Sign-In Card (Glassmorphic)                                */}
            {/* ------------------------------------------------------------------ */}
            <div className="relative z-10 mx-auto w-full max-w-md rounded-3xl border border-slate-200/90 bg-white/80 p-6 shadow-[0_20px_50px_rgba(0,0,0,0.06)] backdrop-blur-xl sm:p-9">
                {/* Header Section */}
                <div className="mb-7 border-b border-slate-100 pb-4 text-center sm:text-right">
                    <h1 className="font-MorabbaBold text-2xl font-bold tracking-wide text-slate-900 sm:text-3xl">
                        ورود به حساب کاربری
                    </h1>
                    <p className="font-IRANYekanXMedium mt-1.5 text-sm text-slate-500">
                        برای دسترسی به کتابخانه، مشخصات خود را وارد کنید.
                    </p>
                </div>

                {/* Form Section */}
                <form onSubmit={handleSubmit} className="space-y-5">
                    {/* Identifier (Username or Email) - Required */}
                    <div className="space-y-1.5">
                        <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                            نام کاربری <span className="text-rose-500">*</span>
                        </label>
                        <div className="relative">
                            <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                <HiOutlineUser className="h-5 w-5" />
                            </span>
                            <input
                                type="text"
                                name="identifier"
                                value={formData.identifier}
                                onChange={handleInputChange}
                                required
                                placeholder="مثال: ryan_dev"
                                className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-4 text-right text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                            />
                        </div>
                    </div>

                    {/* Password - Required */}
                    <div className="space-y-1.5">
                        <label className="font-IRANYekanXMedium block text-xs font-semibold text-slate-700 sm:text-sm">
                            رمز عبور <span className="text-rose-500">*</span>
                        </label>
                        <div className="relative">
                            <span className="pointer-events-none absolute inset-y-0 right-0 flex items-center pr-3.5 text-slate-400">
                                <HiOutlineLockClosed className="h-5 w-5" />
                            </span>
                            <input
                                type={showPassword ? "text" : "password"}
                                name="password"
                                value={formData.password}
                                onChange={handleInputChange}
                                required
                                placeholder="••••••••"
                                className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-11 text-sm text-slate-900 transition-all placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20 focus:outline-none"
                            />
                            {/* Show/Hide Password Button */}
                            <button
                                type="button"
                                onClick={handleTogglePassword}
                                aria-label={
                                    showPassword
                                        ? "مخفی‌سازی رمز عبور"
                                        : "نمایش رمز عبور"
                                }
                                className="absolute inset-y-0 left-0 flex items-center pl-3.5 text-slate-400 transition-colors hover:text-slate-600 focus:outline-none"
                            >
                                {showPassword ? (
                                    <HiOutlineEyeSlash className="h-5 w-5" />
                                ) : (
                                    <HiOutlineEye className="h-5 w-5" />
                                )}
                            </button>
                        </div>
                    </div>

                    {/* Auxiliary Options: Remember Me & Forgot Password */}
                    <div className="flex items-center justify-between pt-1 text-xs sm:text-sm">
                        <label className="flex cursor-pointer items-center gap-2 select-none">
                            <input
                                type="checkbox"
                                name="rememberMe"
                                checked={formData.rememberMe}
                                onChange={handleInputChange}
                                className="h-4 w-4 cursor-pointer rounded border-slate-300 text-amber-500 accent-amber-500 focus:ring-amber-500/30"
                            />
                            <span className="font-IRANYekanXMedium text-slate-600">
                                مرا به خاطر بسپار
                            </span>
                        </label>
                        <Link
                            to="/auth/forgot-password"
                            className="font-IRANYekanXMedium text-amber-600 transition-colors hover:text-amber-700"
                        >
                            فراموشی رمز عبور؟
                        </Link>
                    </div>

                    {/* Submit Button */}
                    <div className="pt-2">
                        <button
                            type="submit"
                            className="font-IRANYekanXMedium w-full rounded-xl bg-linear-to-r from-amber-500 to-orange-600 py-3.5 text-sm font-bold text-white shadow-lg shadow-amber-500/20 transition-all hover:opacity-95 hover:shadow-amber-500/30 active:scale-[0.99] sm:text-base"
                        >
                            ورود به حساب کاربری
                        </button>
                    </div>
                </form>

                {/* Footer Link */}
                <div className="font-IRANYekanXMedium mt-6 border-t border-slate-100 pt-5 text-center text-xs text-slate-500 sm:text-sm">
                    <span>حساب کاربری ندارید؟ </span>
                    <Link
                        to="/auth/register"
                        className="font-semibold text-amber-600 transition-colors hover:text-amber-700"
                    >
                        ثبت‌نام کنید
                    </Link>
                </div>
            </div>
        </div>
    );
}
export default SignInPage;
